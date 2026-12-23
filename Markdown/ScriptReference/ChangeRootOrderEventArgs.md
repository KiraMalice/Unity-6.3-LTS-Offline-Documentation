---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeRootOrderEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeRootOrderEventArgs.html"
source_sha256: f8fbbc3b14318ebdc7a3486c6c9964a7fdddca265dd2ae02f87013bcc491a92e
---

# ChangeRootOrderEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that a GameObject placed at the scene root has been reordered. This happens when [Undo.SetSiblingIndex](Undo.SetSiblingIndex.md) is called or when reordering a root GameObject in the hierarchy under the same parent.

### Properties

| Property | Description |
| --- | --- |
| [instanceId](ChangeRootOrderEventArgs-instanceId.md) | The instance ID of the GameObject being reordered. Note that this is not the instance ID of the Transform component. |
| [scene](ChangeRootOrderEventArgs-scene.md) | The Scene containing the GameObject whose root order index was changed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeRootOrderEventArgs](ChangeRootOrderEventArgs-ctor.md) | Constructs a new instance. |
