---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IUnityLinkerProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IUnityLinkerProcessor.html"
source_sha256: 15b9a83fbc21022fbaf44dfb51448987390c77912068256c51e265030c7de344
---

# IUnityLinkerProcessor

interface in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Implement this interface to receive callbacks related to the running of UnityLinker.

Configure the managed code stripping of a build with this interface. For more information about build callbacks, refer to [Use build callbacks](../Manual/build-callbacks.md).
Additional resources: [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [IFilterBuildAssemblies](Build.IFilterBuildAssemblies.md), [IPostBuildPlayerScriptDLLs](Build.IPostBuildPlayerScriptDLLs.md), [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md)

### Public Methods

| Method | Description |
| --- | --- |
| [GenerateAdditionalLinkXmlFile](Build.IUnityLinkerProcessor.GenerateAdditionalLinkXmlFile.md) | Generates additional link.xml files for preserving additional types and their members. |
