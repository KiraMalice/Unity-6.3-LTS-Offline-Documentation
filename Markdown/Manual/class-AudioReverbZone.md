---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-AudioReverbZone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-AudioReverbZone.html"
source_sha256: 1a52779f2bb81a6ec42f36ff40d3565723b6ffc79fde43f57653424e42d1c454
---

# Reverb Zones

[Switch to Scripting](../ScriptReference/AudioReverbZone.md "Go to AudioReverbZone page in the Scripting Reference")

**Reverb Zones** take an [Audio Clip](class-AudioClip.md) and distorts it depending where the audio listener is located inside the reverb zone. They are used when you want to gradually change from a point where there is no ambient effect to a place where there is one, for example when you are entering a cavern.

## Properties

![The AudioGroup Inspector displays the configurable properties of a Reverb Zone.](../../uploads/Main/AudioReverbZone.png)


The AudioGroup Inspector displays the configurable properties of a Reverb Zone.

| ***Property:*** | ***Function:*** |
| --- | --- |
| **Min Distance** | Represents the radius of the inner circle in the gizmo, this determines the zone where there is a gradually reverb effect and a full reverb zone. |
| **Max Distance** | Represents the radius of the outer circle in the gizmo, this determines the zone where there is no effect and where the reverb starts to get applied gradually. |
| **Reverb Preset** | Determines the reverb effect that will be used by the reverb zone. |

Refer to [Audio Reverb Filter](class-AudioReverbFilter.md) for the rest of this component’s settings.

This diagram illustrates the properties of the reverb zone.

![How the sound works in a reverb zone](../../uploads/Main/ReverbZoneExpl.png)


How the sound works in a reverb zone

## Hints

You can mix reverb zones to create combined effects.

AudioReverbZone
