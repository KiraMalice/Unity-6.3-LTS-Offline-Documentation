---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-type.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-type.html"
source_sha256: e3251d7fd957a0885c05cf38a7c8016d514d520bde8532436b30c88f9cc6ee2f
---

# [SerializedProperty](SerializedProperty.md).type

## Declaration

```csharp
public string type;
```

### Description

Type name of the property. (Read Only)

Returns C# type name of the property for all [SerializedPropertyType](SerializedPropertyType.md) values, except for [SerializedPropertyType.ObjectReference](SerializedPropertyType.ObjectReference.md), [SerializedPropertyType.ManagedReference](SerializedPropertyType.ManagedReference.md) and other internal values of SerializedPropertyType, where the internal serialization type name is returned.  
  
 Additional resources: [arrayElementType](SerializedProperty-arrayElementType.md)
