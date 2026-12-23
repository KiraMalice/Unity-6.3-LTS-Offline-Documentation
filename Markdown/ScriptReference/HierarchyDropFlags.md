---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HierarchyDropFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HierarchyDropFlags.html"
source_sha256: 221cd4de6b0d1938f31f0f673b3093ae4d29386b240d32280c49cbc782e1f70f
---

# HierarchyDropFlags

enumeration

## Declaration

```csharp

```

### Description

Define how dragged objects should be dropped relative to already existing Hierarchy items.

### Properties

| Property | Description |
| --- | --- |
| [None](HierarchyDropFlags.None.md) | Insert dragged object in the Hierarchy. The default flag value is 0. The only case in which DropMode is 0 is when dragging outside items and parentForDraggedObjects is set. Then dropTargetInstanceID is 0 and the target is passed to the parentForDraggedObjects. |
| [DropUpon](HierarchyDropFlags.DropUpon.md) | Drop a dragged object on the Hierarchy item the mouse is hovering over. The hovered-over item is the dropTargetInstanceID and the dropped object is inserted as a child of the target. This flag is also used when dragging and dropping objects from outside the Hierarchy and into and below the last item in the Hierarchy to add to the Scene. In this case, the dropTargetInstanceID is the Scene handle. |
| [DropBetween](HierarchyDropFlags.DropBetween.md) | Drop a dragged object between two Hierarchy sibling items the mouse is hovered over. The dropTargetInstanceID is the Hierarchy item above the hover point, the dropped object is inserted below the target. |
| [DropAfterParent](HierarchyDropFlags.DropAfterParent.md) | Drop a dragged object into the first child position after the parent of the Hierarchy item when the mouse is hovering between the parent and the first child. The dropTargetInstanceID is the first child under a parent and the dropped object is inserted between the parent and the first child. When using DropAfterParent, DropBetween and DropAbove are also used to provide information to locate the dropped object. |
| [SearchActive](HierarchyDropFlags.SearchActive.md) | This flag is set if the Hierarchy is showing search results. If a search is active, only DropUpon is allowed (no other actions can be performed on a partial list of items). |
| [DropAbove](HierarchyDropFlags.DropAbove.md) | Drop a dragged object above the Hierarchy sibling item the mouse is hovered over. The dropTargetInstanceID is the Hierarchy item below the hover point and the dropped object is inserted above the target. |
