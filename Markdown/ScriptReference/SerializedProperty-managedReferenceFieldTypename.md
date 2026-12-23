---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-managedReferenceFieldTypename.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-managedReferenceFieldTypename.html"
source_sha256: e78d6fefc9870894eccc348864c9ab500bdb693fbfe800666485a7d98102103a
---

# [SerializedProperty](SerializedProperty.md).managedReferenceFieldTypename

## Declaration

```csharp
public string managedReferenceFieldTypename;
```

### Description

String corresponding to the value of the managed reference field full type string.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.ManagedReference](SerializedPropertyType.ManagedReference.md). This property is Read Only (you cannot write to it).   
   
  
  
 Contrary to [managedReferenceFullTypename](SerializedProperty-managedReferenceFullTypename.md), this property returns the full static type name for the managed reference field, not the dynamic instance's type.   
   
  
  
 The full static type name string returned has the following format: "[assembly-name] [namespace.][parent-class-names][classname]" where:   
- `[assembly-name]` is the name of the assembly that contains the target type   
- `[namespace.]` is an optional (if empty) namespace followed by a '.'   
- `[parent-class-names]` is a '/' separated list of optional parent class names (in the case of nested class definitions)   
- `[classname]` is the managed reference field class name.   
   
  
  
 Additional resources: [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.ManagedReference](SerializedPropertyType.ManagedReference.md).
