---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.OnSeparatorContextualMenuEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.OnSeparatorContextualMenuEvent.html"
source_sha256: 4a7ac6e8e6c8ed514d62df67c1f57f71f58c26d765704e1553f17ea7edf3da3a
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).OnSeparatorContextualMenuEvent

## Declaration

```csharp
protected void OnSeparatorContextualMenuEvent(UIElements.ContextualMenuPopulateEvent evt,
int separatorIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event. |
| separatorIndex | The index of the separator on which the menu was invoked. |

### Description

This method is automatically called when a contextual menu is about to appear on a StackNode separator.
