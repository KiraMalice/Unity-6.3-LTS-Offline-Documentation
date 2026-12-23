---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticOcclusionCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticOcclusionCulling.html"
source_sha256: 40fbbc1f173515039a8f90013a141c3b692257f0b78450e5bf6828b80a1614d6
---

# StaticOcclusionCulling

class in
UnityEditor

## Declaration

```csharp

```

### Description

StaticOcclusionCulling lets you perform static occlusion culling operations.

### Static Properties

| Property | Description |
| --- | --- |
| [doesSceneHaveManualPortals](StaticOcclusionCulling-doesSceneHaveManualPortals.md) | Does the Scene contain any occlusion portals that were added manually rather than automatically? |
| [isRunning](StaticOcclusionCulling-isRunning.md) | Used to check if asynchronous generation of static occlusion culling data is still running. |
| [umbraDataSize](StaticOcclusionCulling-umbraDataSize.md) | Returns the size in bytes that the PVS data is currently taking up in this Scene on disk. |

### Static Methods

| Method | Description |
| --- | --- |
| [Cancel](StaticOcclusionCulling.Cancel.md) | Used to cancel asynchronous generation of static occlusion culling data. |
| [Clear](StaticOcclusionCulling.Clear.md) | Clears the PVS of the opened Scene. |
| [Compute](StaticOcclusionCulling.Compute.md) | Used to generate static occlusion culling data. |
| [GenerateInBackground](StaticOcclusionCulling.GenerateInBackground.md) | Used to compute static occlusion culling data asynchronously. |
| [RemoveCacheFolder](StaticOcclusionCulling.RemoveCacheFolder.md) | Removes temporary folder used when baking occlusion. |
