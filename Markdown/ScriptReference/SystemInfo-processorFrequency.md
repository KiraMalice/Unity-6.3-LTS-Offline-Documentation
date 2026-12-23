---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-processorFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-processorFrequency.html"
source_sha256: 6cdfd03935fe7a2be268b999ddab61dbfab7698304e76e968e11514ca5ebb8dc
---

# [SystemInfo](SystemInfo.md).processorFrequency

## Declaration

```csharp
public static int processorFrequency;
```

### Description

The processor frequency of the device in MHz (Read Only).

Returns the nominal CPU frequency in MHz, or zero if unknown. The actual CPU frequency might vary depending on device's current load and power conditions, especially on low-powered devices such as phones and laptops.  
  
**Notes:**

- iOS and WebGL platforms do not support querying CPU frequency.
- Some devices might indicate inaccurate processor frequency values to Unity. It's recommended to account for the possibility of inaccuracies when using this property.

Additional resources: [SystemInfo.processorCount](SystemInfo-processorCount.md), [SystemInfo.processorType](SystemInfo-processorType.md).
