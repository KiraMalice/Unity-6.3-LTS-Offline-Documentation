---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidLaunchReport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidLaunchReport.html"
source_sha256: 3dad4586c4ae127a6284ee12d332af8197a3cbf82c132889e92d4b23939c61ae
---

# AndroidLaunchReport

class in
UnityEditor.Android

/

Inherits from:[Build.DefaultLaunchReport](Build.DefaultLaunchReport.md)

## Declaration

```csharp

```

### Description

Provides information about the application launched on Android devices.

Use this class to get information about the application launched on multiple devices at the same time.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class PostLaunchCallback : IPostprocessLaunch
{
	public int callbackOrder => 0;

	private void Log(string message)
	{
		Debug.LogFormat(LogType.Log, LogOption.NoStacktrace, null, message);
	}

	public void OnPostprocessLaunch(ILaunchReport launchReport)
	{
		Log($"Launch callback on {launchReport.buildTarget.TargetName.ToString()}, result: {launchReport.result}");
#if UNITY_ANDROID
		var androidLaunchReport = UnityEditor.Android.AndroidLaunchReportExtensions.AsAndroidReport(launchReport);
		if (androidLaunchReport != null)
		{
			foreach (var launch in androidLaunchReport.Launches)
			{
				Log($"Running '{launch.PackageName}/{launch.ActivityName}' on device '{launch.DeviceId}', Success: {launch.Success}, errors: {launch.Errors}");
			}
		}
#endif
	}
}
```

### Properties

| Property | Description |
| --- | --- |
| [Launches](Android.AndroidLaunchReport.Launches.md) | An array containing information about the application launched on multiple Android devices. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [buildTarget](Build.DefaultLaunchReport-buildTarget.md) | The target platform on which the application build was launched. |
| [result](Build.DefaultLaunchReport-result.md) | The outcome of the application launch. |
