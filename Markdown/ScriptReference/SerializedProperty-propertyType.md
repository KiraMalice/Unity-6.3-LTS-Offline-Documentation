---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-propertyType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-propertyType.html"
source_sha256: 2ee30f629c841b34421af70bec9ca26a745c133b9f49f3752699d3ae54a72201
---

# [SerializedProperty](SerializedProperty.md).propertyType

## Declaration

```csharp
public SerializedPropertyType propertyType;
```

### Description

Type of this property (Read Only).

Property type determines which of the "value" variable accessors are valid.
For example, only [boolValue](SerializedProperty-boolValue.md) is valid for [SerializedPropertyType.Boolean](SerializedPropertyType.Boolean.md)   
   
For numeric types [SerializedPropertyType.Float](SerializedPropertyType.Float.md) and [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md), the best accessor can be determined with [numericType](SerializedProperty-numericType.md),
for example [floatValue](SerializedProperty-floatValue.md) should be used for [SerializedPropertyNumericType.Float](SerializedPropertyNumericType.Float.md) and [doubleValue](SerializedProperty-doubleValue.md) should be used for [SerializedPropertyNumericType.Double](SerializedPropertyNumericType.Double.md).  
  
Additional resources: [SerializedPropertyType](SerializedPropertyType.md), [numericType](SerializedProperty-numericType.md).
