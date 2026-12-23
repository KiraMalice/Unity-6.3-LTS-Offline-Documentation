---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-doubleValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-doubleValue.html"
source_sha256: b13e218639596d25c1ef53611816cba435d52541c6744df4f9326c0b490accda
---

# [SerializedProperty](SerializedProperty.md).doubleValue

## Declaration

```csharp
public double doubleValue;
```

### Description

Value of a float property as a double.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.Float](SerializedPropertyType.Float.md).
For accessing float and double properties. When assigning a float to [doubleValue](SerializedProperty-doubleValue.md), the value is clamped to the range of a float.   
   
  
  
 Additional resources: [floatValue](SerializedProperty-floatValue.md), [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.Float](SerializedPropertyType.Float.md), [SerializedPropertyNumericType.Double](SerializedPropertyNumericType.Double.md).
