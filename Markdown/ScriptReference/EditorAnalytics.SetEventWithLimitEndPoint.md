---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorAnalytics.SetEventWithLimitEndPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorAnalytics.SetEventWithLimitEndPoint.html"
source_sha256: 24692b5d86aaaf1f25554cd3afd872ad40bf3511c07a42a346a89cb401632f2d
---

**Method group is Obsolete**

# [EditorAnalytics](EditorAnalytics.md).SetEventWithLimitEndPoint

## Declaration

```csharp
Obsolete 


public static AnalyticsResult SetEventWithLimitEndPoint(string eventName,
string endPoint,
int ver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventName | Name of the event. |
| ver | Event version number. |
| endPoint | Event end point URL. |

### Description

Use this API to set the event end point URL. Note: This API is for internal use only and is likely change in the future. Do not use in user code.
