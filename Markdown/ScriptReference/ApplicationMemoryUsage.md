---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ApplicationMemoryUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ApplicationMemoryUsage.html"
source_sha256: 52be3430f41dfb24cf90dd61c489a16766da4135116d756f01b0804508bcb52c
---

# ApplicationMemoryUsage

enumeration

## Declaration

```csharp

```

### Description

Describes the application memory usage level.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](ApplicationMemoryUsage.Unknown.md) | The memory usage level of the application is not known. |
| [Low](ApplicationMemoryUsage.Low.md) | Application can safely allocate significant amounts of memory. |
| [Medium](ApplicationMemoryUsage.Medium.md) | Application is at safe memory usage level and has some margin to allocate more. |
| [High](ApplicationMemoryUsage.High.md) | Application is at risk of getting low on memory. To prevent this, avoid allocating significant amounts of memory, and release some resources. |
| [Critical](ApplicationMemoryUsage.Critical.md) | Application is dangerously low on memory and is at risk of being closed by the Operating System. To prevent this, release some resources immediately. |
