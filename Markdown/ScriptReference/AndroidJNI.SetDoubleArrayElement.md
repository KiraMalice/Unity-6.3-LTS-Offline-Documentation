---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetDoubleArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetDoubleArrayElement.html"
source_sha256: 8f1affeca555ed353ce28056b4c5450285b077d27938b5877fefb0dad92d65a4
---

# [AndroidJNI](AndroidJNI.md).SetDoubleArrayElement

## Declaration

```csharp
public static void SetDoubleArrayElement(IntPtr array,
int index,
double val);
```

### Description

Sets the double value of one element in a primitive array.

This function is a special case of SetDoubleArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
