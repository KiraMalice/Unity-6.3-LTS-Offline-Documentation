---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.ArtifactKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.ArtifactKey.html"
source_sha256: ba6bdb1583486522f73b625a4b9fc4f248a758bd7c31ddfdb7959de5e5b94f63
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ArtifactKey

struct in
UnityEditor.Experimental

## Declaration

```csharp

```

### Description

An ArtifactKey is used for specifying an artifact to lookup or produce.

One example of producing an artifact is to run and importer on a specific asset. The importer is specified by type (e.g. typeof(MyImporter) and the asset by its guid. From these two you can create an ArtifactKey and use it to ask the assetdatabase to produce the artifact. You can also create an ArtifactKey from only a guid. In that case the AssetDatabase will automatically select the importer from the list of valid importers.

### Properties

| Property | Description |
| --- | --- |
| [guid](Experimental.ArtifactKey-guid.md) | The guid specifying the asset in question. |
| [importerType](Experimental.ArtifactKey-importerType.md) | The managed type of the importer to use for producing the artifact. |
| [isValid](Experimental.ArtifactKey-isValid.md) | Returns true is the hash value is valid. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [ArtifactKey](Experimental.ArtifactKey-ctor.md) | Construct an ArtifactKey. |
