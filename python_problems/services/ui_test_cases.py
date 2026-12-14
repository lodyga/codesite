from python_problems.models import InterfaceType, ProblemType
from .test_case_parsing import get_field, serialize
from .previews import draw_ascii
from .problem_helpers import get_problem_signature


def get_class_ui_test_cases(problem):
    test_cases = problem.get_shared_testcases(include_hidden=True)
    ui_test_cases = []

    for test_case in test_cases:
        operations = get_field(test_case.data, "operations")
        arguments = get_field(test_case.data, "arguments")
        expected = get_field(test_case.data, "expected")
        explanation = test_case.explanation

        if (len(operations) != len(arguments)):
            raise ValueError("Operations and arguments length mismatch.")

        display_input = ", ".join(
            f"{oper}({', '.join(map(str, arg))})"
            for (oper, arg) in zip(operations, arguments)
        )

        display_input = "(" + display_input + ")"

        ui_test_cases.append({
            "explanation": explanation,
            "id": test_case.id,
            "input": display_input,
            "output": expected,
            "owner_id": test_case.owner_id,
            "source": "shared",
        })

    return ui_test_cases


# Meaby split test cases and previes test cases?
def get_method_ui_test_cases(problem, language):
    test_cases = problem.get_shared_testcases(include_hidden=True)
    signature = get_problem_signature(problem)
    problem_type = problem.problem_type
    parameters = signature["parameters"]
    graph_vertex_count = None
    graph_config = None

    if problem_type == ProblemType.GRAPH:
        graph_config = problem.graph_config
    ui_test_cases = []

    for problem_test_case in test_cases:
        inputs = get_field(problem_test_case.data, "inputs")
        expected = get_field(problem_test_case.data, "expected")
        preview_data = []

        if (not parameters or len(parameters) != len(inputs)):
            raise ValueError("Parameters and inputs length mismatch.")

        display_input = []

        for parameter, value in zip(parameters, inputs):
            serialized_value = serialize(value, language, parameter["type"])
            line = f'{parameter["name"]} = {serialized_value}'
            display_input.append(line)

        raw_display_input = "\n".join(display_input)

        if graph_config:
            vertex_count_parameter = graph_config.get("vertex_count_parameter")
            if vertex_count_parameter:
                graph_vertex_count = next(
                    (
                        value for value, parameter in zip(inputs, parameters)
                        if parameter["name"] == vertex_count_parameter
                    ),
                    None,
                )

        for data, parameter in zip(inputs, parameters):
            if preview := draw_ascii(
                data,
                problem_type,
                parameter["name"],
                parameter["type"],
                graph_config,
                graph_vertex_count,
            ):
                preview_data.append(preview)

        if preview := draw_ascii(
            expected,
            problem_type,
            None,  # Better output type/parameter name?
            signature["return_type"],
            graph_config,
        ):
            preview_data.append(preview)

        expected = serialize(
            expected,
            language,
            signature["return_type"]
        )

        ui_item = {
            "explanation": problem_test_case.explanation,
            "id": problem_test_case.id,
            "input": raw_display_input,
            "output": expected,
            "owner_id": problem_test_case.owner_id,
            "preview": preview_data,
            "source": "shared",
        }

        ui_test_cases.append(ui_item)

    return ui_test_cases


def get_ui_test_cases(problem, language):
    """
    Problem TC format
    [('nums = [2, 7, 11, 15]\ntarget = 9', [0, 1]), ...]
    For binary tree preview
    [([...], [...], <serialized binary tree>), ...]
    """

    if problem.interface_type == InterfaceType.CLASS:
        return get_class_ui_test_cases(problem)
    else:
        return get_method_ui_test_cases(problem, language)
