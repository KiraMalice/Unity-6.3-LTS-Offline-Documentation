---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-native-plugins-create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-native-plugins-create.html"
source_sha256: 273d07261390e84f6d1d0602624efcee1b5f3b8d8085bda333926ead490943b0
---

# Create a native plug-in for Android

To compile a C++ plug-in for Android, use the [Android NDK](https://developer.android.com/ndk/index.html) and familiarize yourself with the steps required to build a shared library or a static library.

If you use C++ to implement the plug-in, you must declare with C linkage to avoid [name mangling issues](http://en.wikipedia.org/wiki/Name_mangling). By default, only C source files that have a .c file extension in the plug-ins have C linkage (not C++).

```
extern "C" {
  float Foopluginmethod ();
}
```

**Note**: If your static library isn’t compiled with `-fno-exceptions` and `-fno-rtti` flags, compatibility issues might cause application build failure.

## Additional resources

- [Import a native plug-in for Android](android-native-plugins-import.md)
