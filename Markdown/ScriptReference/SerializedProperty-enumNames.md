---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-enumNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-enumNames.html"
source_sha256: 44bc97f2bb617f01ed4d11b54f0bd33eced6217ac4bfe08f2513d7223a6bc178
---

# [SerializedProperty](SerializedProperty.md).enumNames

## Declaration

```csharp
public string[] enumNames;
```

### Description

Names of enumeration of an enum property.

Additional resources: [enumDisplayNames](SerializedProperty-enumDisplayNames.md), [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.Enum](SerializedPropertyType.Enum.md), [enumValueIndex](SerializedProperty-enumValueIndex.md).

```csharp
using UnityEditor;
using UnityEngine;

public enum ExampleEnum
{
    ValueFirst = 1,
    ValueSecond = 2,
    ValueThird = 3,
}

public class EnumExample : ScriptableObject
{
    public ExampleEnum MyEnum = ExampleEnum.ValueSecond;

    [MenuItem("Example/SerializedProperty Enum API")]
    static void Example()
    {
        EnumExample obj = ScriptableObject.CreateInstance<EnumExample>();
        SerializedObject serializedObject = new SerializedObject(obj);
        SerializedProperty enumProperty = serializedObject.FindProperty("MyEnum");

        //MyEnum value: 2
        //Name of current value: ValueSecond
        //DisplayName: Value Second
        Debug.Log("MyEnum value: " + enumProperty.intValue +
            "\nName of current value: " + enumProperty.enumNames[enumProperty.enumValueIndex] +
            "\nDisplayName: " + enumProperty.enumDisplayNames[enumProperty.enumValueIndex]);
    }
}
```
