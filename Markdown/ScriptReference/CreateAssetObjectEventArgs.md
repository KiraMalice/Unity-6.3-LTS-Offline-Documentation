---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CreateAssetObjectEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CreateAssetObjectEventArgs.html"
source_sha256: 2c28f0a0ff80e900b4fdbe1122003682891d961466d6ecfd7500e44fe442529f
---

# CreateAssetObjectEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that an asset object has been created. This happens for example when [Undo.RegisterCreatedObjectUndo](Undo.RegisterCreatedObjectUndo.md) is used with an instance of an asset (e.g. [Texture](Texture.md)). Note that this only covers creation of asset objects in memory and not creation of new assets in the project on disk.

### Properties

| Property | Description |
| --- | --- |
| [guid](CreateAssetObjectEventArgs-guid.md) | The GUID of the new asset. |
| [instanceId](CreateAssetObjectEventArgs-instanceId.md) | The instance ID of the modified asset. |
| [scene](CreateAssetObjectEventArgs-scene.md) | The Scene that contains the new asset. This is usually an invalid scene unless the asset is explicitly associated in a scene (e.g. RenderSettings). |

### Constructors

| Constructor | Description |
| --- | --- |
| [CreateAssetObjectEventArgs](CreateAssetObjectEventArgs-ctor.md) | Constructs a new instance. |
