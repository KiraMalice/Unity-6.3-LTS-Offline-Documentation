---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LocationInfo-timestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LocationInfo-timestamp.html"
source_sha256: b31e3f83e5b34517d3874a3b577ea9a3a4c9ba34adb6b47441f5d58d168258b8
---

# [LocationInfo](LocationInfo.md).timestamp

## Declaration

```csharp
public double timestamp;
```

### Description

Timestamp of when the location data was last updated.

The unit and epoch of the timestamp value vary per platform:

- **Android**, **iOS**: The timestamp is the number of seconds since the Unix epoch (January 1, 1970, UTC).
- **Web**: The timestamp is the number of milliseconds since the Unix epoch (January 1, 1970, UTC).
- **UWP**: The timestamp is the number of 100-nanosecond intervals since January 1, 1601 (UTC).
