import re
L=open('/workspace/legal/09-new-ideas/SYLDRUN-PROVISIONAL-DRAFT-2026-11-20.md').read.split('\n')
s='\n'.join(L[21:418])  # sections 1-5 (lines 22-418)
def cut(s,start,end_marker):
    i=s.index(start); j=s.index(end_marker,i); return s[:i]+s[j:]
# figure list intro
s=re.sub(r'\*\*No drawings have been prepared.*?does not itself contain drawings\.','The accompanying drawings, FIG. 1 through FIG. 28, are described briefly as follows.',s,flags=re.S)
s=re.sub(r'\nOptional additional sheets, if counsel wants.*?keep demo-strategy material out of the application\.\n','\n',s,flags=re.S)
# 5.27 -> keep only hardware sentence
s=re.sub(r'### 5\.27 What is not required to practice the invention\n\n.*?\n\n(Syldrun may run on ordinary computers)',r'### 5.27 Platforms\n\n\1',s,flags=re.S)
# 1/4/7 pad section
i=s.index('**Built-in phone lock-screen pad (1 = normal, 4 = kill, 7 = duress).**'); j=s.index('**Dead-man / heartbeat timer.**')
pad=('**Built-in phone lock-screen pad.** the owner further directed that the code be built in on the phone and that the manager or pop-up-screen part be handled for the owner.\n\n'
 'In a preferred phone embodiment of the one-press path, a **small system pop-up pad** appears at the lock screen as part of the phone’s own unlock path. “Built-in” here means an operating-system or secure-enclave credential, or another hardware-backed key, plus that system pad; it does not mean a third-party password-manager application. the usual unlock code is not required to change. A single selection on the pad, made together with that usual code, chooses among normal unlock, kill (halt execution, wipe working memory and keys, and cryptographically brick the copy by zeroizing the sealing key), and duress (the interface looks, to an observer, like a successful normal unlock while the system silently begins wipe, lock, and/or brick, with an optional best-effort silent alert that is not waited on). The mapping of selections to modes, and the hardware-backed verifiers behind it, is provisioned and managed for the owner, so that the owner only makes the selection; the particular mapping is a configuration choice and is not part of this description.\n\n'
 'The test / confirm mode of this section applies to this pad: on a throwaway or sandbox copy, or a distinct test build, the kill selection reports “KILL FIRED” and the duress selection reports “DURESS FIRED,” each logging the simulated action without wiping; a production-armed unit cannot enter or remain in test mode.\n\n'
 'Honest limits remain. Nothing is 100%. A single selection is a low-entropy selector and must be paired with throttling and lockout. An observer who can see the pad may see which selection was made, which can give the duress path away. Secure-enclave storage, duress codes, lock-screen pads, and dead-man / heartbeat timers are known public techniques; they are described here so a person of skill can practice the direction, not as a claim that the owner originated those tools.\n\n')
s=s[:i]+pad+s[j:]
s=s.replace(' A preferred phone embodiment is a built-in OS or secure-enclave system pop-up pad at the lock screen (not a third-party password-manager app), with 1 = normal unlock, 4 = kill, and 7 = duress, the mapping provisioned so the owner only presses the digit, and with test / confirm of 4 and 7 on a throwaway copy.',' A preferred phone embodiment is a built-in OS or secure-enclave system pop-up pad at the lock screen (not a third-party password-manager app), the mode mapping provisioned for the owner, with test / confirm on a throwaway copy.')
s=s.replace('; a preferred phone embodiment is a built-in OS or secure-enclave system pop-up pad at unlock (not a third-party password-manager app) with 1 = normal, 4 = kill, and 7 = duress, and a test / confirm path for 4 and 7 on a throwaway copy.','; and a preferred phone embodiment using a built-in OS or secure-enclave system pop-up pad at unlock (not a third-party password-manager app), with a test / confirm path on a throwaway copy.')
# 5.26 demo refs
s=re.sub(r' Section 6 specifies what a \*\*public demonstration\*\* of that very bottom option may show, and what must be withheld\.','',s)
# names
s=s.replace('The system is named **Syldrun**, a name chosen by the owner.\n','')
s=s.replace('the owner described such a system, named Syldrun, in','the owner described such a system in')
for a,b in [("Syldrun’s","the system’s"),("Syldrun's","the system's"),("Syldrun:","The system:"),("including Syldrun","including the present system"),("a single Syldrun demo","a single demo"),("in the Syldrun context","in the context of the present system"),("of Syldrun","of the system")]:
    s=s.replace(a,b)
s=re.sub(r'(^|\. |\n)Syldrun ',r'\1The system ',s)
s=s.replace('Syldrun','the system')
s=s.replace('this draft’s enabling description','this enabling description').replace('this draft','this application').replace('This draft','This application')
# drop 'Overall system and name' heading title
s=s.replace('### 5.1 Overall system and name','### 5.1 Overall system')
open('clean-sections-1-5.md','w').write(s)
import subprocess
print(subprocess.run(['grep','-n','-iE','syldrun|1 = |4 = |7 = |press(ing)? \\*\\*[47]|counsel|draft|\\bdemo\\b.{0,30}section 6|Gleiryn|Switchoff','clean-sections-1-5.md'],capture_output=True,text=True).stdout)
s=open('clean-sections-1-5.md').read
s=re.sub(r', with 1 = normal unlock, 4 = kill, and 7 = duress, the mode mapping provisioned so the owner only presses the digit, and with test / confirm of 4 and 7 on a throwaway copy\.',', the mode mapping provisioned for the owner, with test / confirm on a throwaway copy.',s)
s=s.replace('except as counsel and operators may require for evidence','except as operators or authorities may require for evidence')
s=re.sub(r'the owner directed that the software be offerable in many tiers.*?under NDAs, contracts, and licenses\.','the owner directed that the software be offerable in many tiers, including free lower tiers (low-tech, cheaper, nothing-important products) and higher tiers kept more restricted.',s,flags=re.S)
open('clean-sections-1-5.md','w').write(s)
print(subprocess.run(['grep','-c','-iE','syldrun|= kill|= duress|counsel|NDA','clean-sections-1-5.md'],capture_output=True,text=True).stdout)
