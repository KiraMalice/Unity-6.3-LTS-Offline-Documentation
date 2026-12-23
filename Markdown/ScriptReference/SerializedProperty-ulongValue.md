---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-ulongValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-ulongValue.html"
source_sha256: aaea35eeb3e8943192d1f1d24f7c997309f0d24eb381230a9ea40100eda4703d
---

# [SerializedProperty](SerializedProperty.md).ulongValue

## Declaration

```csharp
public ulong ulongValue;
```

### Description

Value of an integer property as an unsigned long.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md).
Suitable for accessing values when [numericType](SerializedProperty-numericType.md) is [SerializedPropertyNumericType.UInt64](SerializedPropertyNumericType.UInt64.md), and also supports smaller unsigned types (uint, ushort and byte).  
  
 Additional resources: [longValue](SerializedProperty-longValue.md), [uintValue](SerializedProperty-uintValue.md), [numericType](SerializedProperty-numericType.md), [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md).
