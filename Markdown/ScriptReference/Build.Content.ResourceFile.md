---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ResourceFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ResourceFile.html"
source_sha256: 391a170168170c810a5b12e7601bd8f23d21cbfb1515d51ff42bed327c15fa94
---

# ResourceFile

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Details about a specific file written by the [ContentBuildInterface.WriteSerializedFile](Build.Content.ContentBuildInterface.WriteSerializedFile.md) or [ContentBuildInterface.WriteSceneSerializedFile](Build.Content.ContentBuildInterface.WriteSceneSerializedFile.md) APIs.

Note: this struct and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [fileAlias](Build.Content.ResourceFile-fileAlias.md) | Internal name used by the loading system for a resource file. |
| [fileName](Build.Content.ResourceFile-fileName.md) | Path to the resource file on disk. |
| [serializedFile](Build.Content.ResourceFile-serializedFile.md) | Bool to determine if this resource file represents serialized Unity objects (serialized file) or binary resource data. |
