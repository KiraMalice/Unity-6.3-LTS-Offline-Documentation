---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-autoConfigureConnectedAnchor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-autoConfigureConnectedAnchor.html"
source_sha256: 4d4bc8dea8820631836451bc679171452a60d7a013ddc2756c768093cbe58621
---

# [Joint](Joint.md).autoConfigureConnectedAnchor

## Declaration

```csharp
public bool autoConfigureConnectedAnchor;
```

### Description

Should the `connectedAnchor` be calculated automatically?

If this is enabled, then the `connectedAnchor` property will be calculated automatically to match the global position of the `anchor` property. This is the default behavior. If this is disabled, you can configure the position of the connected anchor using the `connectedAnchor` property.
