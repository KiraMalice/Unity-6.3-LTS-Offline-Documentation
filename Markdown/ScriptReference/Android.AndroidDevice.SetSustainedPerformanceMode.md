---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidDevice.SetSustainedPerformanceMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidDevice.SetSustainedPerformanceMode.html"
source_sha256: a2440aacd5fe37fdb9685c844b1b82806cad80b1f6de4932abfcfc13f5b885f5
---

# [AndroidDevice](Android.AndroidDevice.md).SetSustainedPerformanceMode

## Declaration

```csharp
public static void SetSustainedPerformanceMode(bool enabled);
```

### Description

Set sustained performance mode. When enabled, sustained performance mode is intended to provide a consistent level of performance for a prolonged amount of time.

Internally, this method calls the [Android sustained performance API](https://developer.android.com/reference/android/view/Window#setSustainedPerformanceMode(boolean)). It is not reset when the window loses focus.
