---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.ApplicationExitInfoProvider.GetHistoricalProcessExitInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.ApplicationExitInfoProvider.GetHistoricalProcessExitInfo.html"
source_sha256: ee81b2749b6717850622f88d198ca497d939aa9cecfda7fb7535d519d83ea790
---

# [ApplicationExitInfoProvider](Android.ApplicationExitInfoProvider.md).GetHistoricalProcessExitInfo

## Declaration

```csharp
public static IApplicationExitInfo[] GetHistoricalProcessExitInfo(string packageName,
int pid,
int maxNum);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packageName | Application package name |
| pid | Process ID |
| maxNum | Maximum number of records to return |

### Returns

**IApplicationExitInfo[]**
An array of [ApplicationExitInfo](Android.IApplicationExitInfo.md) records sorted by date.

### Description

Gets records of application terminations including the reasons for the most recent terminations.

Mirrors `android:android.app.ApplicationExitInfo gethistoricalprocessexitreasons() method`. For more information, refer to Android's documentation on [getHistoricalProcessExitReasons method](https://developer.android.com/reference/kotlin/android/app/ActivityManager#gethistoricalprocessexitreasons).
