---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.ApplicationExitInfoProvider.SetProcessStateSummary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.ApplicationExitInfoProvider.SetProcessStateSummary.html"
source_sha256: 0e997c72233addbb011aaa4009971c9d9d2a108e5ee8a99c601806a54c4d1a10
---

# [ApplicationExitInfoProvider](Android.ApplicationExitInfoProvider.md).SetProcessStateSummary

## Declaration

```csharp
public static void SetProcessStateSummary(sbyte[] buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | State data |

### Description

Sets custom state data for the process.

Mirrors `android:android.app.ApplicationExitInfo setprocessstatesummary() method`. For more information, refer to Android's documentation on [setProcessStateSummary method](https://developer.android.com/reference/kotlin/android/app/ActivityManager#setprocessstatesummary).
