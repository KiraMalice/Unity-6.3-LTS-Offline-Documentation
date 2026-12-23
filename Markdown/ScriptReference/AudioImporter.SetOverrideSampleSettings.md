---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioImporter.SetOverrideSampleSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioImporter.SetOverrideSampleSettings.html"
source_sha256: ad50f2931ae88016dadbdde0ec427cfd453bec35c98830a266a3fb6b9b8bf9db
---

# [AudioImporter](AudioImporter.md).SetOverrideSampleSettings

## Declaration

```csharp
public bool SetOverrideSampleSettings(BuildTargetGroup platformGroup,
AudioImporterSampleSettings settings);
```

## Declaration

```csharp
public bool SetOverrideSampleSettings(string platform,
AudioImporterSampleSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platformGroup | The platform which will have the sample settings overridden.  See [BuildTargetGroup](BuildTargetGroup.md) for the complete list of options. |
| platform | The platform which will have the sample settings overridden.  See [BuildTargetGroup](BuildTargetGroup.md) for the complete list of options and type the desired platform enum name in the form of a string. |
| settings | The override settings for the given platform. |

### Returns

**bool**
Returns true if the settings were successfully overriden. Some setting overrides are not possible for the given platform, in which case false is returned and the settings are not registered.

### Description

Sets the override sample settings for the given platform.

For certain target platforms, overriding the audio importer settings may be beneficial for performance or other reasons. This function enables the registration of override settings specific to a given platform.
