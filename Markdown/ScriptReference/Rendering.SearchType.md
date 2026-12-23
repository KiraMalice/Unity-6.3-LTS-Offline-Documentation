---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SearchType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SearchType.html"
source_sha256: 5f6a77b6d4191b55a04552bab172fb99e7e6b6b8f56f92ae50f6b8f0fc17205c
---

# SearchType

enumeration

## Declaration

```csharp

```

### Description

Describe how to use the path in [ResourcePathsBaseAttribute](Rendering.ResourcePathsBaseAttribute.md).

What is the loading method to use? It may vary regarding the resource location. There is also an extra way to find shader by their internal name.

### Properties

| Property | Description |
| --- | --- |
| [ProjectPath](Rendering.SearchType.ProjectPath.md) | Used for resources inside the project (e.g.: in user project or in packages). |
| [BuiltinPath](Rendering.SearchType.BuiltinPath.md) | Used to search in the builtin resources provided with the editor. |
| [BuiltinExtraPath](Rendering.SearchType.BuiltinExtraPath.md) | Used to search in the builtin extra resources provided with the editor. |
| [ShaderName](Rendering.SearchType.ShaderName.md) | Used for shader that should be found by their name. |
