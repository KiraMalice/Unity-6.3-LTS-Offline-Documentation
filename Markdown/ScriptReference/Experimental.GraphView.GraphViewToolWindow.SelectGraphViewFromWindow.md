---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphViewToolWindow.SelectGraphViewFromWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphViewToolWindow.SelectGraphViewFromWindow.html"
source_sha256: 7ae082506402e1477c7c602713af9d8ab60ab71ebdb4d7c3d248594034b94ade
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphViewToolWindow](Experimental.GraphView.GraphViewToolWindow.md).SelectGraphViewFromWindow

## Declaration

```csharp
public void SelectGraphViewFromWindow(Experimental.GraphView.GraphViewEditorWindow window,
Experimental.GraphView.GraphView graphView,
int graphViewIndexInWindow);
```

### Parameters

| Parameter | Description |
| --- | --- |
| window | The window containing the GraphView. |
| graphView | The GraphView. |
| graphViewIndexInWindow | The index of the GraphView in the window (defaults to 0). |

### Description

Associate a GraphView, from a GraphViewEditorWindow, to this tool window.
