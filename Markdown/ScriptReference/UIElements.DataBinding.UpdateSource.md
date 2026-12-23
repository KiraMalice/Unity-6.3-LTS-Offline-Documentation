---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DataBinding.UpdateSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DataBinding.UpdateSource.html"
source_sha256: dffba3208e062438bdb26f3702eb225c48a1036b85c2496275fece24651e4649
---

# [DataBinding](UIElements.DataBinding.md).UpdateSource<TValue>(BindingContext,TValue)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context object containing the necessary information to resolve a binding. |
| value | The resolved value from the data source. |

### Returns

**void**
A [BindingResult](UIElements.BindingResult.md) indicating if the binding update succeeded or not.

### Description

Callback called to allow derived classes to update the data source with the resolved value when a change from the UI is detected.
