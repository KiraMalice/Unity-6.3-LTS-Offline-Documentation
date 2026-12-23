---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetCharArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetCharArrayElement.html"
source_sha256: 38b559d2a174861f44dbe241e5e4bfa8b90e7fcfbb90986449f919e74ff83d5f
---

# [AndroidJNI](AndroidJNI.md).SetCharArrayElement

## Declaration

```csharp
public static void SetCharArrayElement(IntPtr array,
int index,
char val);
```

### Description

Sets the char value of one element in a primitive array.

This function is a special case of SetCharArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
