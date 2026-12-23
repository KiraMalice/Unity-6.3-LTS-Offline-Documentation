---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.ScreenToPanel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.ScreenToPanel.html"
source_sha256: 51c48a5cb13164cdc9ae35cd1e8f2969e1a6049fff95d5fc61b5106f6b44d84d
---

# [RuntimePanelUtils](UIElements.RuntimePanelUtils.md).ScreenToPanel

## Declaration

```csharp
public static Vector2 ScreenToPanel(UIElements.IPanel panel,
Vector2 screenPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The local coordinates reference panel. |
| screenPosition | The screen position to transform. |

### Returns

**Vector2**
A position in panel coordinates that corresponds to the provided screen position.

### Description

Transforms a screen absolute position to its equivalent local coordinate on given panel.

The following example converts the mouse position from screen coordinates to UI Toolkit panel coordinates:

```csharp
using UnityEngine;
using UnityEngine.UIElements;

public class ScreenToPanelConverter : MonoBehaviour
{
    private UIDocument uiDocument;

    void Awake()
    {
        uiDocument = GetComponent<UIDocument>();
    }

    void Update()
    {
        if (uiDocument == null || uiDocument.rootVisualElement == null)
        {
            return;
        }

        // 1. Get the mouse position in screen pixel coordinates (origin is bottom-left).
        Vector2 screenPosition = Input.mousePosition;

        // 2. Invert the Y-axis to match UI Toolkit's top-left origin.
        screenPosition.y = Screen.height - screenPosition.y;

        // 3. Use the panel's utility function to convert from screen space to panel space.
        // This correctly handles any scaling applied by the panel (for example, Scale with Screen Size).
        IPanel panel = uiDocument.rootVisualElement.panel;
        Vector2 panelPosition = RuntimePanelUtils.ScreenToPanel(panel, screenPosition);

        Debug.Log($"Screen Position: {Input.mousePosition}, Panel Position: {panelPosition}");
    }
}
```
