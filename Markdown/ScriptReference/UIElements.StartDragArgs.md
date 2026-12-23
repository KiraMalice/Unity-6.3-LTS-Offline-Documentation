---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.StartDragArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.StartDragArgs.html"
source_sha256: fc93a10ea6e9ad9bb6f69ebd89798413c2f6110aec7ee80ce6d75de3282d20bd
---

# StartDragArgs

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Provides entry points to initialize the new drag-and-drop operation.

### Properties

| Property | Description |
| --- | --- |
| [title](UIElements.StartDragArgs-title.md) | The title displayed near the pointer to identify what is being dragged. Should be set during the BaseVerticalCollectionView.setupDragAndDrop callback. |
| [visualMode](UIElements.StartDragArgs-visualMode.md) | The mode to use for this drag-and-drop operation. |

### Constructors

| Constructor | Description |
| --- | --- |
| [StartDragArgs](UIElements.StartDragArgs-ctor.md) | Initializes a StartDragArgs. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetEntityIds](UIElements.StartDragArgs.SetEntityIds.md) | Sets Entity Ids associated with the current drag-and-drop operation. |
| [SetGenericData](UIElements.StartDragArgs.SetGenericData.md) | Sets data associated with the current drag-and-drop operation. |
| [SetPaths](UIElements.StartDragArgs.SetPaths.md) | Stores an array of paths to assets being dragged during this drag-and-drop operation. |
