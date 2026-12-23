---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CollectionVirtualizationMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CollectionVirtualizationMethod.html"
source_sha256: 7d7fe6fd6e117d0d200d77c6ae853c590d8abb8b04175672efeddf1a7777c330
---

# CollectionVirtualizationMethod

enumeration

## Declaration

```csharp

```

### Description

Options to change the virtualization method used by the collection view to display its content.

### Properties

| Property | Description |
| --- | --- |
| [FixedHeight](UIElements.CollectionVirtualizationMethod.FixedHeight.md) | Collection view won't wait for the layout to update items, as the all have the same height. fixedItemHeight Needs to be set. More performant but less flexible. |
| [DynamicHeight](UIElements.CollectionVirtualizationMethod.DynamicHeight.md) | Collection view will use the actual height of every item when geometry changes. More flexible but less performant. |
