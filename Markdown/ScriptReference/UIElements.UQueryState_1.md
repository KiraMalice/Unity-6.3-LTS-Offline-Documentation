---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryState_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryState_1.html"
source_sha256: bb7abb74b4a04869a31e005ad5c75ce8c77cb3576d5984d6ba621b47a62d62fc
---

# UQueryState<T0>

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Query object containing all the selection rules. The object can be saved and rerun later without re-allocating memory.

### Public Methods

| Method | Description |
| --- | --- |
| [AtIndex](UIElements.UQueryState_1.AtIndex.md) | Selects the nth element matching all the criteria, or null if not enough elements were found. |
| [First](UIElements.UQueryState_1.First.md) | The first element matching all the criteria, or null if none was found. |
| [ForEach](UIElements.UQueryState_1.ForEach.md) | Invokes function on all elements matching the query. |
| [GetEnumerator](UIElements.UQueryState_1.GetEnumerator.md) | Allows traversing the results of the query with foreach without creating GC allocations. |
| [Last](UIElements.UQueryState_1.Last.md) | The last element matching all the criteria, or null if none was found. |
| [RebuildOn](UIElements.UQueryState_1.RebuildOn.md) | Creates a new QueryState with the same selection rules, applied on another VisualElement. |
| [ToList](UIElements.UQueryState_1.ToList.md) | Adds all elements satisfying selection rules to the list. |
