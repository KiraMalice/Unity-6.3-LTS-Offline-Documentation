---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeGameObjectStructureEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeGameObjectStructureEventArgs.html"
source_sha256: 00610f166221438177a1e9f28cb7898189655831d3076329f3b0aa3d872d0f7d
---

# ChangeGameObjectStructureEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that the structure of a [GameObject](GameObject.md) has changed. This happens when a component is added to or removed from the [GameObject](GameObject.md) using [Undo.AddComponent](Undo.AddComponent.md) or [Undo.DestroyObjectImmediate](Undo.DestroyObjectImmediate.md).

Note that multiple changes to the structure (e.g. multiple components added) may be represented by a single event.

### Properties

| Property | Description |
| --- | --- |
| [instanceId](ChangeGameObjectStructureEventArgs-instanceId.md) | The instance ID of the GameObject that has been changed. |
| [scene](ChangeGameObjectStructureEventArgs-scene.md) | The Scene containing the GameObject that has been changed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeGameObjectStructureEventArgs](ChangeGameObjectStructureEventArgs-ctor.md) | Constructs a new instance. |
