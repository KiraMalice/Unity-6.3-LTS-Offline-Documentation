---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IFilterBuildAssemblies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IFilterBuildAssemblies.html"
source_sha256: 214164044c01b09f3f419143cbe7b17c200fb4225e12f8fce951432f3238779b
---

# IFilterBuildAssemblies

interface in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Implement this interface to receive a callback to filter assemblies away from the build.

For more information about build callbacks, refer to [Use build callbacks](../Manual/build-callbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnFilterAssemblies](Build.IFilterBuildAssemblies.OnFilterAssemblies.md) | Will be called after building script assemblies, but makes it possible to filter away unwanted scripts to be included. |
