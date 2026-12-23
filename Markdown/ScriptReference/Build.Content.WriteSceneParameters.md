---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.WriteSceneParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.WriteSceneParameters.html"
source_sha256: 05968604b7f086c700e80d7c431f0f1e726f26e7e48baddc63485ecc2217e7e6
---

# WriteSceneParameters

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

This struct collects all the WriteSceneSerializedFile parameters in to a single place.

### Properties

| Property | Description |
| --- | --- |
| [globalUsage](Build.Content.WriteSceneParameters-globalUsage.md) | The global lighting information to use when writing the serialized file. |
| [preloadInfo](Build.Content.WriteSceneParameters-preloadInfo.md) | The set of external object dependencies that need to be loaded when loading the resulting serialzied file. |
| [referenceMap](Build.Content.WriteSceneParameters-referenceMap.md) | The set of external objects that can be referenced by this serialized file. |
| [sceneBundleInfo](Build.Content.WriteSceneParameters-sceneBundleInfo.md) | Optional Parameter used when writing a scene serialized file for an Asset Bundle. |
| [scenePath](Build.Content.WriteSceneParameters-scenePath.md) | The original scene asset path. |
| [settings](Build.Content.WriteSceneParameters-settings.md) | The settings to use when writing the serialized file. |
| [usageSet](Build.Content.WriteSceneParameters-usageSet.md) | The the texture, material, mesh, and shader usage tags to use when writing the serialized file. |
| [writeCommand](Build.Content.WriteSceneParameters-writeCommand.md) | The struct of internal file name, list of objects, and order of objects to use when writing the serialized file. |
