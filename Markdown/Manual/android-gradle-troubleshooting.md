---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-gradle-troubleshooting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-gradle-troubleshooting.html"
source_sha256: ba5438ec33db3e10b05b59126e6ecf759b7286ebf5cfecf669af2782b5c2c51e
---

# Troubleshooting Gradle build issues for Android

When you build your Android project using Gradle, you might run into build errors, especially if you’re using additional Android libraries or a custom `AndroidManifest.xml`. Gradle considers certain issues as errors and stops the build process. These issues include duplicate symbols, references to resources that don’t exist, or a library project that sets the same attribute as the main application.

You can resolve most of these issues by editing an `AndroidManifest.xml` file, either the main application manifest file, or one in a library your project uses.

The following sections include common Gradle build errors you might experience and how to resolve them.

- [Missing resource referenced in manifest](#missing-resource)
- [Minimum SDK version declared in manifest](#minSDKVersion)
- [Duplicate file names in APK](#duplicate-filenames)
- [Multiple libraries using the same package name](#packagename-conflict)
- [Conflicting manifest attributes](#attribute-conflict)

If you experience any issues not covered in these sections, [export your Android project](android-export-process.md) as a Gradle project and build it from the command line. Building from the command line provides detailed error messages and helps you diagnose complex issues more quickly.

## Missing resource referenced in manifest

The `AndroidManifest.xml` file, either the main application manifest file or one in a library, references a resource, such as an application icon or label string that doesn’t exist in your project.

### Symptom

The build fails with an error message indicating a non-existent resource referenced in the `AndroidManifest.xml` file.

### Cause

This can occur when you copy your main manifest to a library project without removing resource references.

### Resolution

To resolve a missing resource error, follow these steps:

1. Open the `AndroidManifest.xml` file and locate the attribute that references the missing resource.
2. Remove the attribute from one of the Android manifest files, typically the one from the library.

## Minimum SDK version declared in manifest

The `android:minSdkVersion` attribute is declared in an `AndroidManifest.xml` file instead of in the `build.gradle` file. This can occur in the main manifest or in the Android library directory manifests. This doesn’t apply to `aar` plug-ins.

### Symptom

The build fails with an error indicating that the `android:minSdkVersion` is declared in a manifest file.

### Cause

Android builds require you to define the minimum SDK version in the `build.gradle` file and not in the manifest file. The build fails if the `<uses-sdk>` element remains in the main manifest or in a library directory manifest.

### Resolution

To fix this issue, follow these steps:

1. Open the main manifest `AndroidManifest.xml` file.
2. Remove the `<uses-sdk android:minSdkVersion>` element from the manifest.
3. Check the manifests in library directories for the element and remove it if present.
4. Specify the minimum SDK version in the `build.gradle` file.

**Note**: If you don’t use a custom Gradle template, Unity automatically handles the `minSdkVersion`. If you use a custom Gradle template, ensure that you specify the `minSdkVersion` in the `defaultConfig` section of the template.

## Duplicate file names in APK

The same file name exists in multiple locations, either in your main application and a library, or across multiple libraries.

### Symptom

A build error indicating duplicate file names.

### Cause

The build process copies all files into the same APK package. Therefore, any duplicate file names cause a build failure.

### Resolution

To resolve duplicate file name issue, remove the duplicate file from one of the locations.

## Multiple libraries using the same package name

A library uses the same Java package name as the main application or another library.

### Symptom

The build fails with an error message indicating a Java package name conflict.

### Cause

Gradle doesn’t allow you to use the same Java package name in both your main application and a library, or across multiple libraries.

### Resolution

To resolve conflict between package names, follow these steps:

1. Identify the library with the conflicting package name from the build error.
2. Rename the library’s package to something unique. If the library contains significant code, rename the package through **Player Settings** > **Android** > **Package Name**.

## Conflicting manifest attributes

A library attempts to override attributes from the main `AndroidManifest.xml` file, such as the application icon or label string.

### Symptom

A build error indicating an attribute conflict during the build process.

### Cause

A library attempts to override attributes from the main `AndroidManifest.xml` file causing a merge conflict during the build process.

### Resolution

To resolve conflicting attributes, use either of the following approaches:

- Remove the conflicting attribute from the library’s Android manifest file.
- Add a `tools:replace` attribute to the application tag to specify how Gradle should resolve the merge conflict.

## Additional resources

- [Build your application for Android](android-BuildProcess.md)
- [Android App Manifest](android-manifest.md)
- [Troubleshooting for Android](android-troubleshooting.md)
