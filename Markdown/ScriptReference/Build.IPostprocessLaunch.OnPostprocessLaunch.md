---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPostprocessLaunch.OnPostprocessLaunch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPostprocessLaunch.OnPostprocessLaunch.html"
source_sha256: a744177c833339219fada8ecd254d02c92a993d442570cb88cf4e8ad3d87252d
---

# [IPostprocessLaunch](Build.IPostprocessLaunch.md).OnPostprocessLaunch

## Declaration

```csharp
public void OnPostprocessLaunch(Build.ILaunchReport launchReport);
```

### Parameters

| Parameter | Description |
| --- | --- |
| launchReport | A report containing information about the launch, such as the target platform on which the application was launched and outcome of the process. Some platforms such as Android provide additional launch information which you can obtain by performing a necessary cast. |

### Description

Implement this method to receive a callback after Unity attempts to launch the application.

Unity invokes this callback regardless of whether the application launch was successful or not.  
  
The following platforms are not supported:

- Nintendo Switch
- PlayStation 4
- PlayStation 5
- Xbox One
- Xbox Series X|S.

Additional resources: [AndroidLaunchReportExtensions.AsAndroidReport](Android.AndroidLaunchReportExtensions.AsAndroidReport.md)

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
