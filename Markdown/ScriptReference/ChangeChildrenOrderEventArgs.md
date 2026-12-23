---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeChildrenOrderEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeChildrenOrderEventArgs.html"
source_sha256: d6b5bcd575cb7144616b8385b9b32c0a91796c46f5c01dac8b20e7b53225ecee
---

# ChangeChildrenOrderEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that a GameObject's children have been reordered. This happens when [Undo.RegisterChildrenOrderUndo](Undo.RegisterChildrenOrderUndo.md) is called or when reordering a child in the hierarchy under the same parent.

### Properties

| Property | Description |
| --- | --- |
| [instanceId](ChangeChildrenOrderEventArgs-instanceId.md) | The instance ID of the parent GameObject whose children have been reordered. Note that this is not the instance ID of the Transform component. |
| [scene](ChangeChildrenOrderEventArgs-scene.md) | The Scene containing the GameObject whose children were reordered. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeChildrenOrderEventArgs](ChangeChildrenOrderEventArgs-ctor.md) | Constructs a new instance. |
