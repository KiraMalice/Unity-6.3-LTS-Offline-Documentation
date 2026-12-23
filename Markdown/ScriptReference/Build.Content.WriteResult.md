---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.WriteResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.WriteResult.html"
source_sha256: c141ec113cfbd5b638f9979b525955949c7bc2aed2f6471ad040474e6c4ec4c8
---

# WriteResult

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Struct containing the results from the ContentBuildPipeline.WriteSerialziedFile and ContentBuildPipeline.WriteSceneSerialziedFile APIs.

Note: this struct and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [externalFileReferences](Build.Content.WriteResult-externalFileReferences.md) | The collection of externally referenced files. |
| [includedSerializeReferenceFQN](Build.Content.WriteResult-includedSerializeReferenceFQN.md) | SerializeReference instances fully qualified name which were included in the serialized file. |
| [includedTypes](Build.Content.WriteResult-includedTypes.md) | Types that were included in the serialized file. |
| [resourceFiles](Build.Content.WriteResult-resourceFiles.md) | Collection of files written by the ContentBuildInterface.WriteSerializedFile or ContentBuildInterface.WriteSceneSerializedFile APIs. |
| [serializedObjects](Build.Content.WriteResult-serializedObjects.md) | Collection of objects written to the serialized file. |
