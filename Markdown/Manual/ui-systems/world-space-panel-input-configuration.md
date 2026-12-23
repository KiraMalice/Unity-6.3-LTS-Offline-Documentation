---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/ui-systems/world-space-panel-input-configuration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/ui-systems/world-space-panel-input-configuration.html"
source_sha256: 4ece273d774eb36d86662c5a5012cd164841b90d056a04b9a46c96a98ba0647a
---

# Panel Input Configuration properties reference

The **Panel Input Configuration** component provides properties to configure the input settings for the World Space UI, and to specify how UI Toolkit interacts with uGUI (Unity UI).

## World Space Options properties

The following table describes the properties available for **World Space Options**:

| **Property** | **Description** |
| --- | --- |
| **Interaction Layers** | Select one or more Physics layers to cast World Space rays and determine pointer event targets. |
| **Max Interaction Distance** | Set how far away interactions with World Space UI are possible. Defaults to unlimited (infinity), but you can customize it for XR or performance needs. The distance uses GameObject units, consistent with transform positions and Camera clipping planes. |
| **Default Event Camera Is Main Camera** | Enable or disable the use of the main camera as the event camera to transform screen positions into World Space rays.  If enabled and the main camera changes, the event camera automatically updates to the new camera. If no main camera is active, Unity disables screen-based events until a main camera becomes active. |
| **Event Cameras** | Set one or more cameras to transform screen positions into World Space rays when the main camera isn’t used.   If you specify multiple cameras, Unity processes them sequentially until one produces a ray that hits a Collider. **Note**: If you don’t specify any event cameras, Unity disables screen-based events. |

## Event System Interaction properties

You can use the **Event System Interaction** properties to configure how the UI Toolkit interacts with the uGUI system.

### Panel Input Redirection

The **Panel Input Redirection** property determines whether the uGUI EventSystem redirects panel input. If enabled, you can choose from the following options:

- **Auto-switch (redirect from EventSystem if present)** (default): As long as an EventSystem is active, it serves as the source of input for all UI. Otherwise, UIToolkit’s built-in input handles the input.
- **No input redirection**: UI Toolkit’s built-in input handles the input, regardless of whether an EventSystem is active.
- **Always redirect from EventSystem (wait if unavailable)**: Input remains disabled until an EventSystem is active, at which point it becomes the input source. Use this mode to dynamically enable or disable all UI input by toggling the EventSystem component.

### Auto Create Panel Components

The **Auto Create Panel Components** property determines whether to automatically create UI Toolkit components under the EventSystem to handle input redirection between UI Toolkit and uGUI panels.

If you enable this option, Unity automatically creates the following components:

- **Panel Event Handler**
- **Panel Raycaster**
- **World Document Raycaster**

If you disable this option, ensure to assign a **World Document Raycaster** component for each World Space event camera. You must also ensure that each panel has an associated **[Panel Raycaster](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-PanelRaycaster.html)** and **[Panel Event Handler](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-PanelEventHandler.html)** component through your C# code. The following code example shows how to do this:

```
using UnityEngine;
using UnityEngine.UIElements;

// Add this component to a GameObject to automatically initialize the following components
// - PanelRaycaster
// - PanelEventHandler
public class PanelComponentsInitializer : MonoBehaviour
{
    public UIDocument uiDocument;

    void Start()
    {
        InitComponents(uiDocument.rootVisualElement.panel);
    }

    void InitComponents(IPanel panel)
    {
        var panelRaycaster = GetComponent<PanelRaycaster>();
        if (panelRaycaster != null)
            panelRaycaster.panel = panel;

        var panelEventHandler = GetComponent<PanelEventHandler>();
        if (panelEventHandler != null)
            panelEventHandler.panel = panel;
    }
}
```

## Additional resources

- [Runtime Panel Settings](../UIE-Runtime-Panel-Settings.md)
- 📚 **Documentation**:[XR UI Toolkit World Space support](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@latest/index.html?subfolder=/manual/ui-world-space-ui-toolkit-support.html)
