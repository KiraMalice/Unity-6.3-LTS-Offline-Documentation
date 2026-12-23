---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.html"
source_sha256: af55e9536dcc1445c75dfe482c67c78c5b01ec4e117f9421e648c1ce9681dc23
---

# TypeCache

class in
UnityEditor

## Declaration

```csharp

```

### Description

Provides methods for fast type extraction from assemblies loaded into the Unity Domain.

Use `TypeCache` to access attributes and derived types information. This cache allows arbitrary Editor code to achieve better performance, compared to using System.Reflection, by leveraging a native cached type information.  
  
It is a common use case to extract types marked with a specific attribute, or for classes that extend or implement a specific type, when building or extending the Unity Editor.
Iterating types in the current domain is usually a slow operation that scales linearly based on the number of types.  
  
To speed up type extraction, the Editor builds an acceleration table, on the native side, that contains information about type attributes and derived classes and interfaces.

```csharp
using UnityEditor;
using System;
using System.Collections.Generic;
using System.Linq;

public class VolumeComponent {}

public class Example
{
    static List<Type> s_VolumeComponents;
    static Example()
    {
        s_VolumeComponents = TypeCache.GetTypesDerivedFrom<VolumeComponent>().ToList();
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [GetFieldsWithAttribute](TypeCache.GetFieldsWithAttribute.md) | Retrieves an unordered collection of fields marked with the T attribute. |
| [GetMethodsWithAttribute](TypeCache.GetMethodsWithAttribute.md) | Retrieves an unordered collection of methods marked with the T attribute. |
| [GetTypesDerivedFrom](TypeCache.GetTypesDerivedFrom.md) | Retrieves an unordered collection of types derived from the T type. |
| [GetTypesWithAttribute](TypeCache.GetTypesWithAttribute.md) | Retrieves an unordered collection of types marked with the T attribute. |
