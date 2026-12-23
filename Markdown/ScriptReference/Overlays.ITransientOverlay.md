---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.ITransientOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.ITransientOverlay.html"
source_sha256: 427815ec513bbdeedd3d05f643f312c426a11776751d58def638ab56d6dec386
---

# ITransientOverlay

interface in
UnityEditor.Overlays

## Declaration

```csharp

```

### Description

Transient Overlays are a type of [Overlay](Overlays.Overlay.md) that is not controlled by a user, and only drawn in the active Scene View when requested by the [visible](Overlays.ITransientOverlay-visible.md) property. Implementing [ITransientOverlay](Overlays.ITransientOverlay.md) in an [Overlay](Overlays.Overlay.md) class designates it for this special behavior.

### Properties

| Property | Description |
| --- | --- |
| [visible](Overlays.ITransientOverlay-visible.md) | Use visible to enable or disable the rendering of this Overlay. |
