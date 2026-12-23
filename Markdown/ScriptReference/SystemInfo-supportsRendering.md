---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsRendering.html"
source_sha256: 277ce6233c894b8d7d1192cf172bb03fe6d8597a55d67114003b4aacf9b20382
---

# [SystemInfo](SystemInfo.md).supportsRendering

## Declaration

```csharp
public static bool supportsRendering;
```

### Description

Returns true when the platform supports rendering and there is a graphics device available.

On Dedicated Server builds this value is always `false`. On Standalone builds this value is `false` when running with the -nographics argument.
