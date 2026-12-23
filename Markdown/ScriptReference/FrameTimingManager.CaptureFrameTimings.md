---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTimingManager.CaptureFrameTimings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTimingManager.CaptureFrameTimings.html"
source_sha256: 318c00a00ba0b6d361e2a4a61971aefa523c55cc7fcce31756d9b1a527893401
---

# [FrameTimingManager](FrameTimingManager.md).CaptureFrameTimings

## Declaration

```csharp
public static void CaptureFrameTimings();
```

### Description

This function triggers the FrameTimingManager to capture a snapshot of FrameTiming's data, that can then be accessed by the user.

The FrameTimingManager tries to capture as many frames as the platform allows but will only capture complete timings from finished and valid frames so the number of frames it captures may vary. This will also capture platform specific extended frame timing data if the platform supports more in depth data specifically available to it.

```csharp
using Unity.Profiling;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
	FrameTiming[] m_FrameTimings = new FrameTiming[10];

	void Update()
	{
		// Instruct FrameTimingManager to collect and cache information
		FrameTimingManager.CaptureFrameTimings();

		// Read cached information about N last frames (10 in this example)
		// The returned value tells how many frames are actually returned
		var ret = FrameTimingManager.GetLatestTimings((uint)m_FrameTimings.Length, m_FrameTimings);
		if (ret > 0)
		{
			// Your code logic here
		}
	}
}
```
