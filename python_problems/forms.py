import json
from django import forms
from django.core.exceptions import ValidationError
from .models import Problem, Solution, ProblemTestCase, InterfaceType, ProblemType


def _contains_json_object(value):
    if isinstance(value, dict):
        return True
    if isinstance(value, list):
        return any(_contains_json_object(item) for item in value)
    return False


def _format_shared_test_cases(value, level=0):
    indentation = "  " * level
    if isinstance(value, dict):
        if not value:
            return "{}"
        entries = [
            f'{"  " * (level + 1)}{json.dumps(key, ensure_ascii=False)}: '
            f'{_format_shared_test_cases(item, level + 1)}'
            for key, item in value.items()
        ]
        return "{\n" + ",\n".join(entries) + f"\n{indentation}" + "}"
    if isinstance(value, list):
        if not value:
            return "[]"
        if not any(_contains_json_object(item) for item in value):
            return json.dumps(value, ensure_ascii=False, separators=(", ", ": "))
        entries = [
            f'{"  " * (level + 1)}{_format_shared_test_cases(item, level + 1)}'
            for item in value
        ]
        return "[\n" + ",\n".join(entries) + f"\n{indentation}" + "]"
    return json.dumps(value, ensure_ascii=False)


class PrettyJSONField(forms.JSONField):
    def prepare_value(self, value):
        if isinstance(value, forms.fields.InvalidJSONInput):
            return value
        if value is None:
            return ""
        return json.dumps(
            value,
            indent=2,
            ensure_ascii=False,
            cls=self.encoder,
        )


class ProblemForm(forms.ModelForm):
    signature = PrettyJSONField(
        required=False,
        help_text="Function parameters and return type.",
    )
    graph_config = PrettyJSONField(
        required=False,
        help_text=(
            'Optional graph preview settings, e.g. '
            '{"parameter": "edges", "representation": "edge_list", '
            '"vertex_count_parameter": "n", "directed": false}.'
        ),
    )
    shared_test_cases = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 8}),
        help_text=(
            'A JSON array of test-case objects. Each item needs a "data" field; '
            '"is_hidden" and "explanation" are optional.'
        ),
        label="Test cases",
    )

    class Meta:
        model = Problem
        fields = [
            "title",
            "url",
            "difficulty",
            "description",
            "tags",
            "signature",
            "interface_type",
            "problem_type",
            "method_name",
            "class_name",
            "comparison_type",
            "is_in_place",
            "graph_config",
        ]

    def __init__(self, *args, **kwargs):
        self.current_user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        self._set_interface_type_dependent_fields()

        signature_field = self.fields["signature"]
        signature_field.widget.attrs.update({
            "rows": 16,
            "class": "form-control font-monospace",
            "spellcheck": "false",
        })
        graph_config_field = self.fields["graph_config"]
        graph_config_field.widget.attrs.update({
            "rows": 8,
            "class": "form-control font-monospace",
            "spellcheck": "false",
        })
        self.fields["shared_test_cases"].widget.attrs.update({
            "rows": 16,
            "class": "form-control font-monospace",
            "spellcheck": "false",
        })

        if self.instance.pk:
            shared_test_cases = self.instance.get_shared_testcases(
                include_hidden=True
            )
            if self.current_user and self.current_user.is_authenticated:
                shared_test_cases = shared_test_cases.filter(
                    owner=self.current_user
                )

            self.fields["shared_test_cases"].initial = _format_shared_test_cases(
                [
                    {
                        "data": test_case.data,
                        "is_hidden": test_case.is_hidden,
                        "explanation": test_case.explanation,
                    }
                    for test_case in shared_test_cases
                ]
            )

    def _set_interface_type_dependent_fields(self):
        interface_type = (
            self.data.get("interface_type")
            if self.is_bound
            else self.initial.get("interface_type", self.instance.interface_type)
        )
        is_class_interface = interface_type == InterfaceType.CLASS

        if is_class_interface:
            self.fields["method_name"].widget.attrs["disabled"] = "disabled"
        else:
            self.fields["method_name"].widget.attrs.pop("disabled", None)

        if is_class_interface:
            self.fields["class_name"].widget.attrs.pop("disabled", None)
        else:
            self.fields["class_name"].widget.attrs["disabled"] = "disabled"

    def clean_shared_test_cases(self):
        raw_value = self.cleaned_data.get("shared_test_cases", "").strip()
        if not raw_value:
            return []

        try:
            data = json.loads(raw_value)
        except json.JSONDecodeError:
            # Keep accepting the previous one-test-case-per-line format.
            lines = [line.strip()
                     for line in raw_value.splitlines() if line.strip()]
            test_cases = []
            for index, line in enumerate(lines, start=1):
                try:
                    test_cases.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    raise ValidationError(
                        f"Line {index} is not valid JSON: {exc.msg}"
                    ) from exc
        else:
            if data == []:
                return []
            if (
                isinstance(data, list)
                and all(
                    isinstance(test_case, dict) and "data" in test_case
                    for test_case in data
                )
            ):
                test_cases = data
            else:
                test_cases = [data]

        parsed_test_cases = []

        for index, data in enumerate(test_cases, start=1):
            if (not isinstance(data, list) and not isinstance(data, dict)):
                raise ValidationError(
                    f"Test case {index} must be a JSON list or object."
                )

            # Backward compatible format: raw test case payload as list/dict.
            if isinstance(data, list) or "data" not in data:
                parsed_test_cases.append({
                    "data": data,
                    "is_hidden": False,
                    "explanation": "",
                })
                continue

            test_case_data = data.get("data")
            is_hidden = data.get("is_hidden", False)
            explanation = data.get("explanation", "")

            if not isinstance(test_case_data, (list, dict)):
                raise ValidationError(
                    f"Test case {index} key `data` must be a JSON list or object."
                )
            if not isinstance(is_hidden, bool):
                raise ValidationError(
                    f"Test case {index} key `is_hidden` must be true/false."
                )
            if not isinstance(explanation, str):
                raise ValidationError(
                    f"Test case {index} key `explanation` must be a string."
                )

            parsed_test_cases.append({
                "data": test_case_data,
                "is_hidden": is_hidden,
                "explanation": explanation,
            })

        return parsed_test_cases

    def clean_graph_config(self):
        graph_config = self.cleaned_data.get("graph_config")
        if graph_config is None:
            return {}
        if not isinstance(graph_config, dict):
            raise ValidationError("Graph configuration must be a JSON object.")
        return graph_config

    def clean_method_name(self):
        if self.cleaned_data.get("interface_type") == InterfaceType.CLASS:
            return ""

        method_name = self.cleaned_data.get("method_name")
        if not method_name:
            return ""

        return method_name

    def save(self, commit=True):
        parsed_test_cases = self.cleaned_data.get("shared_test_cases", [])
        problem = super().save(commit=commit)

        if commit:
            test_case_owner = self.current_user or problem.owner
            if not test_case_owner:
                raise ValidationError(
                    "Problem owner is required to save test cases.")

            problem.testcases.filter(owner=test_case_owner).delete()
            ProblemTestCase.objects.bulk_create([
                ProblemTestCase(
                    problem=problem,
                    owner=test_case_owner,
                    data=test_case_payload["data"],
                    is_hidden=test_case_payload["is_hidden"],
                    explanation=test_case_payload["explanation"],
                    order=index,
                )
                for index, test_case_payload in enumerate(parsed_test_cases, start=1)
            ])
        else:
            self._pending_shared_test_cases = parsed_test_cases

        return problem


class SolutionForm(forms.ModelForm):
    source_code = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 20}),
    )


class SolutionCreateForm(SolutionForm):
    class Meta:
        model = Solution
        exclude = ["owner", "test_cases"]


class SolutionUpdateForm(SolutionForm):
    class Meta:
        model = Solution
        exclude = ["problem", "language", "owner", "test_cases"]


class ProblemTestCaseCreateForm(forms.ModelForm):
    class Meta:
        model = ProblemTestCase
        fields = ["problem", "data", "is_hidden", "order", "explanation"]


class ProblemTestCaseUpdateForm(forms.ModelForm):
    class Meta:
        model = ProblemTestCase
        fields = ["problem", "data", "is_hidden", "order", "explanation"]
