---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ProbeBakeRequest-dering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ProbeBakeRequest-dering.html"
source_sha256: 4535a5459d459d3e9273803d1e40171d6e916bb9ee7e6982705566c2a1a292ae
---

# [ProbeBakeRequest](LightTransport.ProbeBakeRequest.md).dering

## Declaration

```csharp
public bool dering;
```

### Description

When true applies deringing to the probes in the request.

Deringing is a technique that will remove sharp ringing artifacts that can occur in a SH lightprobe. The technique will filter the data, so the probe can loose contrast and bleed lighting into adjacent directions.
