---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelInputConfiguration-processWorldSpaceInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelInputConfiguration-processWorldSpaceInput.html"
source_sha256: 5d94127aaf1ac6371df8394816e31c74250a056be7e14f4df7ac787750cd91d5
---

# [PanelInputConfiguration](UIElements.PanelInputConfiguration.md).processWorldSpaceInput

## Declaration

```csharp
public bool processWorldSpaceInput;
```

### Description

This option is enabled by default, allowing panels that use the World Space rendering mode to receive events.
When disabled, only Screen Space Overlay panels receive events.

World Space events require at least one Event Camera to transform screen positions into world-space rays.
