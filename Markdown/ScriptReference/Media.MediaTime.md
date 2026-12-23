---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.MediaTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.MediaTime.html"
source_sha256: afcac05701f5b74e8639e0003ac0dbe54112bc7c618800bfb692a71d8b1ffa6c
---

# MediaTime

struct in
UnityEditor.Media

## Declaration

```csharp

```

### Description

Time representation for use with media containers.

A [MediaTime](Media.MediaTime.md) can be thought of as "sample #`count` at `rate` Hz".  
  
This representation is precise, even for large values, because the sample count and rate are stored separately and do not make use of floating point storage.

### Static Properties

| Property | Description |
| --- | --- |
| [Invalid](Media.MediaTime.Invalid.md) | Invalid time value. |

### Properties

| Property | Description |
| --- | --- |
| [count](Media.MediaTime-count.md) | The sample count for the time value. |
| [rate](Media.MediaTime-rate.md) | The rate used for converting the count into seconds. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MediaTime](Media.MediaTime-ctor.md) | Creates a time value with an integer number of seconds, using 1Hz for the rate. |

### Operators

| Operator | Description |
| --- | --- |
| [double](Media.MediaTime-operator_double.md) | Returns the time value expressed as a floating point number of seconds. |
