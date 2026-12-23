---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-longValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-longValue.html"
source_sha256: 77a7f3c5b8995f2e9dac00130cf46e6dac231f00d6957f25166c232a6a50aeeb
---

# [SerializedProperty](SerializedProperty.md).longValue

## Declaration

```csharp
public long longValue;
```

### Description

Value of an integer property as a long.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md).
Most appropriate for long properties ([SerializedPropertyNumericType.Int64](SerializedPropertyNumericType.Int64.md)), but can be used with all integer types of 64 bits or less, although [ulongValue](SerializedProperty-ulongValue.md) is recommended for [SerializedPropertyNumericType.UInt64](SerializedPropertyNumericType.UInt64.md).   
   
When assigning a value to [longValue](SerializedProperty-longValue.md), the value is clamped in the range of the property's declared type. For example, a property that is declared as a ushort is clamped between 0 and 65,535.  
  
 Additional resources: [intValue](SerializedProperty-intValue.md), [ulongValue](SerializedProperty-ulongValue.md), [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md).
