---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IOrderedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IOrderedCallback.html"
source_sha256: 1c56ef2272482be4f6dc2ba1ec2764c7880d2bee5c0cf8905bbe756255beef71
---

# IOrderedCallback

interface in
UnityEditor.Build

## Declaration

```csharp

```

### Description

Interface that provides control over callback order.

This is the base class for build callback interfaces, for example [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md), [IPreprocessShaders](Build.IPreprocessShaders.md), [IProcessSceneWithReport](Build.IProcessSceneWithReport.md), [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md), and [IUnityLinkerProcessor](Build.IUnityLinkerProcessor.md).  
  
Every class that implements these interfaces must define the callbackOrder property with a "get" accessor.

### Properties

| Property | Description |
| --- | --- |
| [callbackOrder](Build.IOrderedCallback-callbackOrder.md) | Returns a numeric value that determines the order in which the build callback is invoked. |
