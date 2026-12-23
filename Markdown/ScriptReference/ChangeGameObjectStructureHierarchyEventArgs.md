---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ChangeGameObjectStructureHierarchyEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ChangeGameObjectStructureHierarchyEventArgs.html"
source_sha256: 47f406022a930594f6d2c4d517c5199a05f00b764475c396ff964386e8388bb2
---

# ChangeGameObjectStructureHierarchyEventArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

A change of this type indicates that the structure of a [GameObject](GameObject.md) has changed and any [GameObject](GameObject.md) in the hierarchy below it might have changed. This happens for example when [Undo.RegisterFullObjectHierarchyUndo](Undo.RegisterFullObjectHierarchyUndo.md) is used.

An event of this type means that essentially anything on the [GameObject](GameObject.md) or any object in the hierarchy below it might have changed in arbitrary ways. This includes deletion and creation of additional objects, adding or deleting components, changes to the hierarchical structure, or modified properties.

### Properties

| Property | Description |
| --- | --- |
| [instanceId](ChangeGameObjectStructureHierarchyEventArgs-instanceId.md) | The instance ID of the GameObject that has been changed. |
| [scene](ChangeGameObjectStructureHierarchyEventArgs-scene.md) | The scene containing the GameObject that has been changed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChangeGameObjectStructureHierarchyEventArgs](ChangeGameObjectStructureHierarchyEventArgs-ctor.md) | Constructs a new instance. |
