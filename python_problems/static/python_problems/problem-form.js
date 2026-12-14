document.addEventListener("DOMContentLoaded", () => {
   const interfaceTypeField = document.getElementById("id_interface_type");
   const methodNameField = document.getElementById("id_method_name");
   const classNameField = document.getElementById("id_class_name");

   if (
      !interfaceTypeField ||
      !methodNameField ||
      !classNameField
   ) {
      return;
   }

   function syncInterfaceTypeFields() {
      const isClassInterface = interfaceTypeField.value === "class";

      methodNameField.disabled = isClassInterface;
      classNameField.disabled = !isClassInterface;
   }

   syncInterfaceTypeFields();
   interfaceTypeField.addEventListener("change", syncInterfaceTypeFields);
});
