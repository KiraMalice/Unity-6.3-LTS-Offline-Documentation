---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelInputConfiguration.PanelInputRedirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelInputConfiguration.PanelInputRedirection.html"
source_sha256: 4e1a4f91a0fc47a2a008f6333dae5930c37b1c31908975689ae4b92f9f9a00ea
---

# PanelInputRedirection

enumeration

## Declaration

```csharp

```

### Description

Indicates whether the uGUI EventSystem redirects panel input.

When the uGUI EventSystem redirects panel input, panel components
handle the EventSystem events and translate them into equivalent
UI Toolkit events if applicable.
This allows scenes to contain a mix of UI Toolkit and uGUI content
with a common logic.

### Properties

| Property | Description |
| --- | --- |
| [AutoSwitch](UIElements.PanelInputConfiguration.PanelInputRedirection.AutoSwitch.md) | As long as an EventSystem is active, it serves as the source of input for all UI. Otherwise, UIToolkit's built-in input handles the input. |
| [Never](UIElements.PanelInputConfiguration.PanelInputRedirection.Never.md) | UIToolkit's built-in input handles the input, regardless of whether an EventSystem is active. |
| [Always](UIElements.PanelInputConfiguration.PanelInputRedirection.Always.md) | Input remains disabled until an EventSystem is active, at which point it becomes the input source. Use this mode to dynamically activate or deactivate all UI input by toggling the EventSystem component. |
