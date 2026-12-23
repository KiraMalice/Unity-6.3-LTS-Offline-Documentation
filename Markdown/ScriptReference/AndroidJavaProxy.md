---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaProxy.html"
source_sha256: 917e7c0cc239194c7787b8fe80f3b55d0b86d4bd07e1bcadc370aa8dc32a184c
---

# AndroidJavaProxy

class in
UnityEngine

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

This class can be used to implement any java interface. Any java vm method invocation matching the interface on the proxy object will automatically be passed to the c# implementation.

Unity invokes the proxy method on the Java thread that calls the interface method, which isn't always the Unity main thread. To dispatch work to the Unity main thread, use [AndroidApplication.InvokeOnUnityMainThread](Android.AndroidApplication.InvokeOnUnityMainThread.md), which blocks the calling thread until the delegate completes and has no effect in the Editor.  
  
Android requires UI operations, such as showing a dialog, to run on the Android UI thread. The following example wraps the dialog call in `runOnUiThread` for that reason. You can also use [AndroidApplication.InvokeOnUIThread](Android.AndroidApplication.InvokeOnUIThread.md) to dispatch to that thread.  
  
**Note**: this API can be used from a custom thread, but requires that thread to be attached to JVM first. Refer to [AndroidJNI.AttachCurrentThread](AndroidJNI.AttachCurrentThread.md).

```csharp
// Opens an android date picker dialog and grabs the result using a callback.
using UnityEngine;
using System;

class ExampleClass : MonoBehaviour
{
    private static DateTime selectedDate = DateTime.Now;

    class DateCallback : AndroidJavaProxy
    {
        public DateCallback() : base("android.app.DatePickerDialog$OnDateSetListener") {}
        void onDateSet(AndroidJavaObject view, int year, int monthOfYear, int dayOfMonth)
        {
            selectedDate = new DateTime(year, monthOfYear + 1, dayOfMonth);
            // If you have no longer any uses for the object, it must be disposed to prevent a leak
            view.Dispose();
        }
    }

    void OnGUI()
    {
        if (GUI.Button(new Rect(15, 15, 450, 75), string.Format("{0:yyyy-MM-dd}", selectedDate)))
        {
            var activity = new AndroidJavaClass("com.unity3d.player.UnityPlayer").GetStatic<AndroidJavaObject>("currentActivity");
            activity.Call("runOnUiThread", new AndroidJavaRunnable(() =>
            {
                new AndroidJavaObject("android.app.DatePickerDialog", activity, new DateCallback(), selectedDate.Year, selectedDate.Month - 1, selectedDate.Day).Call("show");
            }));
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [javaInterface](AndroidJavaProxy-javaInterface.md) | Java interface implemented by the proxy. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AndroidJavaProxy](AndroidJavaProxy-ctor.md) |  |

### Public Methods

| Method | Description |
| --- | --- |
| [equals](AndroidJavaProxy-equals.md) | The equivalent of the java.lang.Object equals() method. |
| [hashCode](AndroidJavaProxy-hashCode.md) | The equivalent of the java.lang.Object hashCode() method. |
| [Invoke](AndroidJavaProxy.Invoke.md) | Called by the java vm whenever a method is invoked on the java proxy interface. You can override this to run special code on method invocation, or you can leave the implementation as is, and leave the default behavior which is to look for c# methods matching the signature of the java method. |
| [toString](AndroidJavaProxy-toString.md) | The equivalent of the java.lang.Object toString() method. |
