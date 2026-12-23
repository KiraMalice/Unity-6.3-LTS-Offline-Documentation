---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ProbeBakeRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ProbeBakeRequest.html"
source_sha256: 192861ab280d716fd0a113b3771726126f90500b4caef38f8b75be2079bc20a6
---

# ProbeBakeRequest

struct in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

The ProbeBakeRequest contains all the data needed to bake a collection of probes. Can be added to a [BakeInput](LightTransport.InputExtraction.BakeInput.md).

### Properties

| Property | Description |
| --- | --- |
| [bakeOutputFolderPath](LightTransport.ProbeBakeRequest-bakeOutputFolderPath.md) | The folder used to store the output when the probes in the request are baked. |
| [dering](LightTransport.ProbeBakeRequest-dering.md) | When true applies deringing to the probes in the request. |
| [ignoreDirectEnvironment](LightTransport.ProbeBakeRequest-ignoreDirectEnvironment.md) | When true ignores baking direct environment lighting into the probe. |
| [ignoreIndirectEnvironment](LightTransport.ProbeBakeRequest-ignoreIndirectEnvironment.md) | When true ignores baking indirect environment lighting into the probe. |
| [indirectScale](LightTransport.ProbeBakeRequest-indirectScale.md) | A scale to apply to the indirect probe lighting. |
| [outputTypes](LightTransport.ProbeBakeRequest-outputTypes.md) | A bitmask that describes the outputs to bake for the probes in this request. Additional resources: ProbeBakeRequestOutput. |
| [positionLength](LightTransport.ProbeBakeRequest-positionLength.md) | The number of probe positions in this request. |
| [positionOffset](LightTransport.ProbeBakeRequest-positionOffset.md) | The probe position offset of this request into the position array held by the BakeInput that contains this request. |
| [postProcessOutputFolderPath](LightTransport.ProbeBakeRequest-postProcessOutputFolderPath.md) | The folder used to store the output when the probes in the request are postprocessed. |
| [pushoff](LightTransport.ProbeBakeRequest-pushoff.md) | Pushoff value used when baking the probes in the request. |
