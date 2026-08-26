Sometimes, you might want to try a beta version of a [Bonsai](https://bonsai-rx.org/) library that is not yet released on Nuget but you don't want to have to compile and link the package yourself. If the package maintainer automatically builds Nuget Packages as part of their continuous integration workflows like Open Ephys does (e.g. [OpenEphys.Onix1](https://github.com/open-ephys/bonsai-onix1/actions/), you can download a prerelease version of a package to try it out! Here is how to do that:

> [!TIP]
> When messing around with unreleased packages, its a good idea to try them in a sandbox. An easy way to do this is to use a portable Bonsai application.
> To do that, [download and extract the zip archive](https://bonsai-rx.org/docs/articles/installation.html), open the folder, and run `Bonsai.exe`. When you're done playing around, you can just delete the unzipped folder. The packages you install when following the proceeding instructions will not interfere with system-wide Bonsai installations.
>
> <img width="772" height="269" alt="image" src="https://github.com/user-attachments/assets/eb554e7f-ed56-49c0-ac3d-e36441c22afe" />

# Configuring and using a local package source
1. Download the Nuget package you want to try. For example, in [OpenEphys.Onix1](https://github.com/open-ephys/bonsai-onix1/actions/), you can click on a run and download the Nuget Packages in the "Artifacts" section. This will download a zip file that you can extract somewhere on your computer. 

![image](https://github.com/user-attachments/assets/2e9116f3-66bb-4232-821a-0d4abe973f8f)

2. Open Bonsai and click on Manage Packages:

![image](https://github.com/user-attachments/assets/ebffa56a-600a-42f6-bc30-af58ff1026f5)

3. Click the Gear Icon in the package manager

![image](https://github.com/user-attachments/assets/b2d64d85-a82b-4414-846e-262913799ea3)

4. Click the Plus icon to add a new package source. Provide a descriptive Name and set the Source to the folder you downloaded in step 1. Then click OK

![image](https://github.com/user-attachments/assets/d08073b4-088c-4418-b4f6-4b6664c2aa30)

5. Back in the package manager, select the source defined in step 4 your Package source:

![image](https://github.com/user-attachments/assets/a8a0a869-c0e9-4f05-8de4-e1df6de6912c)

4. Make sure  the Include prerelease checkbox is ticked since these builds are, prerelease by definition 

![image](https://github.com/user-attachments/assets/104451d6-01e5-4f58-b07b-4e2cfc05485c)

6. You can now install and test the local Nuget package!


