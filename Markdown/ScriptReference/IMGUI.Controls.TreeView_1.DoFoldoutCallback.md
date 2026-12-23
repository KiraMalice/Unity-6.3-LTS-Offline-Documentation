---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DoFoldoutCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DoFoldoutCallback.html"
source_sha256: 54f3e6cb2b592cdf01272247609c2190e4dd8caf440a35b6324698f0ca3f4a66
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).DoFoldoutCallback

## Declaration

```csharp
public delegate bool DoFoldoutCallback(Rect position,
bool expandedState,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rect to draw the foldout. |
| expandedState | Current foldout state. |
| style | Toggle button style. |

### Returns

**bool**
Returns true if the foldout is still expanded. Otherwise, returns false.

### Description

Callback signature used to override the TreeView foldout. See [foldoutOverride](IMGUI.Controls.TreeView_1-foldoutOverride.md).
