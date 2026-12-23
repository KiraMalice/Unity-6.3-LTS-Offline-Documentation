---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.WriteParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.WriteParameters.html"
source_sha256: 5d0de7bddb8623361c6051acbf44ab80a90ff5dcc27a624d7397d443aeed356c
---

# WriteParameters

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

This struct collects all the WriteSerializedFile parameters in to a single place.

### Properties

| Property | Description |
| --- | --- |
| [bundleInfo](Build.Content.WriteParameters-bundleInfo.md) | Optional Parameter used when writing a serialized file for an Asset Bundle. |
| [globalUsage](Build.Content.WriteParameters-globalUsage.md) | The global lighting information to use when writing the serialized file. |
| [preloadInfo](Build.Content.WriteParameters-preloadInfo.md) | The set of external object dependencies that need to be loaded when loading the resulting serialized file. |
| [referenceMap](Build.Content.WriteParameters-referenceMap.md) | The set of external objects that can be referenced by this serialized file. |
| [settings](Build.Content.WriteParameters-settings.md) | The settings to use when writing the serialized file. |
| [usageSet](Build.Content.WriteParameters-usageSet.md) | The the texture, material, mesh, and shader usage tags to use when writing the serialized file. |
| [writeCommand](Build.Content.WriteParameters-writeCommand.md) | The struct of internal file name, list of objects, and order of objects to use when writing the serialized file. |
