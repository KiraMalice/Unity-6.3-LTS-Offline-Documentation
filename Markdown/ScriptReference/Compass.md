---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass.html"
source_sha256: 7b8a663e903ed7f18e2b7bd32d22d745bdbb9cb52fc2bea14f4832cd38dcef31
---

# Compass

class in
UnityEngine

/

Implemented in:[UnityEngine.InputLegacyModule](UnityEngine.InputLegacyModule.md)

## Declaration

```csharp

```

### Description

Interface into compass functionality.

### Properties

| Property | Description |
| --- | --- |
| [enabled](Compass-enabled.md) | Use to enable or disable compass. Note, that if you want Input.compass.trueHeading property to contain a valid value, you must also enable location updates. To do this, call Input.location.Start().Note: On the web platform, the compass is available only with an HTTPS connection, except during development when you might use http://localhost. |
| [headingAccuracy](Compass-headingAccuracy.md) | Accuracy of heading reading in degrees. |
| [magneticHeading](Compass-magneticHeading.md) | The heading in degrees relative to the magnetic North Pole. (Read Only) |
| [rawVector](Compass-rawVector.md) | The raw geomagnetic data measured in microteslas. (Read Only) |
| [timestamp](Compass-timestamp.md) | Indicates the time elapsed since the compass heading was last updated. (Read Only) |
| [trueHeading](Compass-trueHeading.md) | The heading in degrees relative to the geographic North Pole. (Read Only) |
