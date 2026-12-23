---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-managedReferenceFullTypename.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-managedReferenceFullTypename.html"
source_sha256: 1a0866f3f1e09cc0fa2e7023857c2982b040436eaecc1898305f82959c38edf8
---

# [SerializedProperty](SerializedProperty.md).managedReferenceFullTypename

## Declaration

```csharp
public string managedReferenceFullTypename;
```

### Description

String corresponding to the value of the managed reference object (dynamic) full type string.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.ManagedReference](SerializedPropertyType.ManagedReference.md). This property is Read Only (you cannot write to it).   
   
  
  
 The full type name string returned has the following format: "[assembly-name] [namespace.][parent-class-names][classname]" where:   
- `[assembly-name]` is the name of the assembly that contains the target type   
- `[namespace.]` is an optional (if empty) namespace followed by a '.'   
- `[parent-class-names]` is a '/' separated list of optional parent class names (in the case of nested class definitions)   
- `[classname]` is the actual dynamic type name of the managed object class.   
   
  
  
 'null' references return an empty type string.  
  
 Additional resources: [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.ManagedReference](SerializedPropertyType.ManagedReference.md).
