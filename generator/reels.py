PC=dict(x=540,y=1175,s=.78)
R={}
R['R1']=dict(title='Brief checklist',scenes=[
 dict(line='Stop!',head='STOP.',hs=300,extra='rings',bg='shapes.png',blur=0,sp=.95,pre=.12,post=.45),
 dict(line='Your animation will flop if your brief skips this.',head='Your animation will *flop* if your brief skips this.',hs=92,phone=dict(ui='flop',ry0=-.4,ry1=.0,**PC),bg='shapes.png',blur=0,pre=0,post=.15,cont=True),
 dict(line='One. A single message.',head='A single message.',k='1 of 3',hs=100,phone=dict(ui='brief',ry0=-.45,ry1=-.12,tk=[1.2,99,99],**PC),bg='office.png',blur=8),
 dict(line='Two. A specific audience.',head='A specific audience.',k='2 of 3',hs=100,phone=dict(ui='audience',ry0=.4,ry1=.1,**PC),bg='desklight.png',blur=7),
 dict(line='Three. A clear next step.',head='A clear next step.',k='3 of 3',hs=100,phone=dict(ui='brief',ry0=.45,ry1=.12,tk=[-1,-1,.9],btn=1.5,**PC),bg='office.png',blur=12),
 dict(line='Contact us to learn more.',layout='end',bg='bg1.png',blur=0,pre=.3,post=1.2),
])
R['R2']=dict(title='Pulso promo',scenes=[
 dict(line='Everyone is using AI to make animated reels.',head='Everyone is using *AI* to make animated reels.',hs=92,phone=dict(ui='analytics',ry0=-.45,ry1=-.1,**PC),bg='camera.png',blur=4,pre=.08,post=.15),
 dict(line='Then they lock the method behind a course.',head='Then they *lock* the method behind a course.',hs=92,extra='lock',bg='deskdark.png',blur=8),
 dict(line='What if you skipped the course?',head='What if you *skipped* the course?',hs=100,extra='unlock',bg='office.png',blur=9),
 dict(line='Meet Pulso.',head='Meet *Pulso.*',hs=150,extra='pulsobig',bg='bg2.png',blur=0,sfx=[('shimmer',.1)]),
 dict(line='We create your content and post it.',head='We create your content and post it.',hs=80,extra='pulsosmall',phone=dict(ui='calendar',x=720,y=1175,s=.78,ry0=-.5,ry1=-.25),bg='desklight.png',blur=7),
 dict(line='Contact us to learn more.',layout='end',bg='bg1.png',blur=0,pre=.3,post=1.2),
])
R['R3']=dict(title='Three mistakes',scenes=[
 dict(line='Three mistakes make your animation look cheap.',head='Three mistakes make your animation look *cheap.*',hs=88,extra='mistakes',bg='shapes.png',blur=0,pre=.08,post=.15),
 dict(line='One. Too many ideas.',head='Too many ideas.',k='Mistake 1',num='1',hs=100,phone=dict(ui='clutter',x=540,y=1175,s=.78,ry0=.45,ry1=.15),bg='office.png',blur=8),
 dict(line='Two. Text nobody can read.',head='Text nobody can read.',k='Mistake 2',hs=92,phone=dict(ui='tiny',x=540,y=1175,s=.78,ry0=-.55,ry1=-.3),bg='desklight.png',blur=7),
 dict(line='Three. No next step.',head='No next step.',k='Mistake 3',num='3',hs=100,phone=dict(ui='dead',x=540,y=1175,s=.78,ry0=.45,ry1=.15),bg='office.png',blur=12),
 dict(line='Contact us to learn more.',layout='end',bg='bg1.png',blur=0,pre=.3,post=1.2),
])
PL=dict(x=340,y=1175,s=.78)
R['R4']=dict(title='Pulso daily',scenes=[
 dict(line='Posting every day is the hard part.',head='Posting every day is the *hard* part.',hs=84,phone=dict(ui='streak',ry0=.45,ry1=.15,**PC),pre=.08,post=.15),
 dict(line='Ideas. Scripts. Animation. Editing.',head='Ideas. Scripts. Animation. Editing.',hs=78,xc=dict(n='pipeline',x=540,y=1160,sc=.95)),
 dict(line='Pulso handles all of it.',head='*Pulso* handles all of it.',hs=110,extra='pulsobig',sfx=[('shimmer',.1)]),
 dict(line='Then it posts for you.',head='Then it *posts* for you.',hs=96,extra='pulsosmall',phone=dict(ui='calendar',x=720,y=1175,s=.78,ry0=-.5,ry1=-.25)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R5']=dict(title='Three seconds',scenes=[
 dict(line='You have three seconds.',head='You have *three* seconds.',hs=104,xc=dict(n='countdown',x=540,y=1120,sc=.9),pre=.08,post=.15),
 dict(line='One. A bold first line.',head='A bold first line.',k='1 of 3',hs=100,phone=dict(ui='hookline',ry0=-.45,ry1=-.12,**PC)),
 dict(line='Two. Movement from frame one.',head='Movement from frame one.',k='2 of 3',hs=92,phone=dict(ui='motion',ry0=.4,ry1=.1,**PC)),
 dict(line='Three. A reason to stay.',head='A reason to stay.',k='3 of 3',hs=100,phone=dict(ui='retention',ry0=-.4,ry1=-.1,**PC)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R6']=dict(title='Explainer videos',scenes=[
 dict(line='Nobody reads long product pages.',head='Nobody reads long *product pages.*',hs=92,phone=dict(ui='wall',ry0=-.4,ry1=-.1,**PC),pre=.08,post=.15),
 dict(line='They watch a thirty second video.',head='They watch a *thirty second* video.',hs=88,phone=dict(ui='player',ry0=.4,ry1=.1,**PC)),
 dict(line='Problem. Solution. Result.',head='Problem. Solution. Result.',hs=88,xc=dict(n='flow3',x=540,y=1150,sc=.95)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R7']=dict(title='Logo animation',scenes=[
 dict(line='Your logo is a still image.',head='Your *logo* is a still image.',hs=88,xc=dict(n='logostill',x=540,y=1150,sc=.95),pre=.08,post=.15),
 dict(line='Make it move.',head='Make it *move.*',hs=120,xc=dict(n='logoanim',x=540,y=1150,sc=.95)),
 dict(line='A five second intro. Every video.',head='A five second intro. Every video.',hs=80,phone=dict(ui='timeline',ry0=.45,ry1=.15,**PC)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R8']=dict(title='Motion ads',scenes=[
 dict(line='Static ads get scrolled past.',head='Static ads get *scrolled past.*',hs=92,phone=dict(ui='feed',mode='fast',ry0=-.4,ry1=-.1,**PC),pre=.08,post=.15),
 dict(line='Motion stops the scroll.',head='Motion *stops* the scroll.',hs=100,phone=dict(ui='feed',mode='stop',ry0=.4,ry1=.1,**PC)),
 dict(line='We make your ads move.',head='We make your ads *move.*',hs=100,xc=dict(n='adcard',x=540,y=1140,sc=.95)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R9']=dict(title='Documentaries',scenes=[
 dict(line='Some stories need more than a caption.',head='Some stories need *more* than a caption.',hs=88,phone=dict(ui='feed',mode='stop',ry0=.4,ry1=.1,**PC),pre=.08,post=.15),
 dict(line='We make short documentaries.',head='We make short *documentaries.*',hs=100,phone=dict(ui='player2',ry0=-.45,ry1=-.12,**PC)),
 dict(line='Researched. Scripted. Voiced. Edited.',head='Researched. Scripted. *Voiced.* Edited.',hs=88,phone=dict(ui='timeline',ry0=.45,ry1=.15,**PC)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])

R['R10']=dict(title='New style demo',scenes=[
 dict(line='Still no video for your brand?',head='No video for your *brand?*',hs=92,shock=True,chips=[dict(t='NO REACH',x=210,y=750),dict(t='NO LEADS',x=540,y=750),dict(t='NO STORY',x=870,y=750)],b3d=dict(k='orbit',cfg=dict(title='Your brand',sub='Today',num=0,pct=0,cards=[['Views','0'],['Leads','0'],['Reach','0'],['Shares','0'],['Saves','0']],items=['No video yet','No story told','No new leads'])),pre=.08,post=.15),
 dict(line='Animation makes people stop.',head='Animation makes people *stop.*',hs=96,b3d=dict(k='bars',cfg=dict(pct=312))),
 dict(line='We turn your story into motion.',head='We turn your story into *motion.*',hs=84,b3d=dict(k='tiles',cfg={})),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])

R['R11']=dict(title='Social content done for you',scenes=[
 dict(line='Posting daily is exhausting.',head='Posting daily is *exhausting.*',hs=92,shock=True,chips=[dict(t='NO TIME',x=210,y=750),dict(t='NO IDEAS',x=540,y=750),dict(t='NO PLAN',x=870,y=750)],b3d=dict(k='orbit',cfg=dict(title='Your content',sub='This week',num=0,pct=0,cards=[['Posts','0'],['Reach','0'],['Saves','0'],['Leads','0'],['Shares','0']],items=['No time','No ideas','No plan'])),pre=.08,post=.15),
 dict(line='We make your content for you.',head='We make your *content* for you.',hs=88,b3d=dict(k='bars',cfg=dict(pct=240))),
 dict(line='Planned. Animated. Automated.',head='Planned. Animated. *Automated.*',hs=96,phone=dict(ui='calendar',ry0=-.45,ry1=-.12,**PC)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R12']=dict(title='Documentary structure',scenes=[
 dict(line='Every documentary needs three things.',head='Every documentary needs *three* things.',hs=88,shock=True,chips=[dict(t='HOOK',x=210,y=750),dict(t='STORY',x=540,y=750),dict(t='PROOF',x=870,y=750)],b3d=dict(k='orbit',cfg=dict(title='Documentary',sub='Structure',num=3,pct=100,cards=[['Hook','1'],['Story','2'],['Proof','3'],['Voice','4'],['Edit','5']],items=['A strong hook','A real story','Clear proof'])),pre=.08,post=.15),
 dict(line='A hook. A story. And proof.',head='A hook. A story. And *proof.*',hs=96,phone=dict(ui='timeline',ry0=.45,ry1=.15,**PC)),
 dict(line='We make short documentaries.',head='We make short *documentaries.*',hs=92,b3d=dict(k='tiles',cfg={})),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R13']=dict(title='Captions on mute',scenes=[
 dict(line='Most people watch on mute.',head='Most people watch on *mute.*',hs=96,shock=True,chips=[dict(t='NO SOUND',x=210,y=750),dict(t='NO CAPTIONS',x=540,y=750),dict(t='NO REACH',x=870,y=750)],phone=dict(ui='feed',mode='stop',ry0=.4,ry1=.1,**PC),pre=.08,post=.15),
 dict(line='So add captions and motion.',head='So add captions and *motion.*',hs=92,b3d=dict(k='bars',cfg=dict(pct=180))),
 dict(line='We design videos that work without sound.',head='We design videos that work without *sound.*',hs=80,phone=dict(ui='player',ry0=-.45,ry1=-.12,**PC)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R14']=dict(title='Storyboard first',scenes=[
 dict(line='Skip the storyboard and pay twice.',head='Skip the storyboard, pay *twice.*',hs=92,shock=True,chips=[dict(t='REWORK',x=210,y=750),dict(t='DELAYS',x=540,y=750),dict(t='WASTE',x=870,y=750)],phone=dict(ui='clutter',ry0=.4,ry1=.1,**PC),pre=.08,post=.15),
 dict(line='Plan every scene first.',head='Plan every *scene* first.',hs=96,b3d=dict(k='orbit',cfg=dict(title='Storyboard',sub='Plan',num=5,pct=100,cards=[['Scene 1','Hook'],['Scene 2','Story'],['Scene 3','Proof'],['Scene 4','Offer'],['Scene 5','Next step']],items=['Write the script','Sketch each scene','Approve the plan']))),
 dict(line='Then animation goes fast.',head='Then animation goes *fast.*',hs=100,phone=dict(ui='timeline',ry0=-.45,ry1=-.12,**PC)),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])
R['R15']=dict(title='Founder story documentary',scenes=[
 dict(line='Your story is your best content.',head='Your story is your best *content.*',hs=88,shock=True,chips=[dict(t='FOUNDERS',x=210,y=750),dict(t='BRANDS',x=540,y=750),dict(t='STORIES',x=870,y=750)],b3d=dict(k='tiles',cfg={}),pre=.08,post=.15),
 dict(line='We turn it into a short documentary.',head='We turn it into a short *documentary.*',hs=84,phone=dict(ui='player2',ry0=-.45,ry1=-.12,**PC)),
 dict(line='We handle every step.',head='We handle every *step.*',hs=100,b3d=dict(k='orbit',cfg=dict(title='Your film',sub='Progress',num=100,pct=100,cards=[['Research','Done'],['Script','Done'],['Voice','Done'],['Edit','Done'],['Export','Done']],items=['Research done','Script done','Edit done']))),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2),
])

R['K1']=dict(title='Kinetic test',scenes=[
 dict(line='A founder opens your site at 1 AM.',key=['1','AM.'],pre=.05,post=.12),
 dict(line='Wall of text. Three seconds. Gone.',key=['Gone.'],cont=True,pre=.05,post=.12),
 dict(line='Now picture twenty seconds of motion.',key=['motion.'],cont=True,pre=.05,post=.12),
 dict(line='One clear idea. Understood instantly.',key=['instantly.'],cont=True,pre=.05,post=.12),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2,cont=True),
])

R['K2']=dict(title='Kinetic test 2',scenes=[
 dict(line='Buyers decide in three seconds.',key=['three'],pre=.05,post=.12),
 dict(line='So show it in motion instead.',key=['motion'],cont=True,pre=.05,post=.12),
 dict(line='One idea per scene. Twenty seconds.',key=['Twenty'],cont=True,pre=.05,post=.12),
 dict(line='Clear. Memorable. Easy to share.',key=['share.'],cont=True,pre=.05,post=.12),
 dict(line='Contact us to learn more.',layout='end',pre=.3,post=1.2,cont=True),
])

R['K3']=dict(title='K3',scenes=[{'line': 'Three mistakes make animation look cheap.', 'key': ['cheap.'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Fix them with one idea per video.', 'key': ['idea'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Large text. One clear next step.', 'key': ['step.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [1, ' action']}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K6']=dict(title='K6',scenes=[{'line': 'Long product pages lose buyers.', 'key': ['lose'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Show problem, solution, result.', 'key': ['result.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Explain it in thirty seconds.', 'key': ['thirty'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [30, 's']}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K5']=dict(title='K5',scenes=[{'line': 'You have three seconds.', 'key': ['three'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False}, {'line': 'Bold first line. Movement from frame one.', 'key': ['movement'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Three rules hold attention.', 'key': ['attention.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [3, ' rules']}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K7']=dict(title='K7',scenes=[{'line': 'Your logo is a still image.', 'key': ['still'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': False}, {'line': 'Make it move for five seconds.', 'key': ['move'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [5, 's']}, {'line': 'Instant brand recognition.', 'key': ['recognition.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K8']=dict(title='K8',scenes=[{'line': 'Static ads get scrolled past.', 'key': ['past.'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Motion stops the scroll.', 'key': ['scroll.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Lead with the benefit. One action.', 'key': ['action.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [1, ' action']}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K9']=dict(title='K9',scenes=[{'line': 'Some stories need more than a caption.', 'key': ['more'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': False}, {'line': 'Hook. Story. Proof.', 'key': ['Proof.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [3, ' parts']}, {'line': 'We make short documentaries.', 'key': ['documentaries.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K10']=dict(title='K10',scenes=[{'line': 'No video for your brand?', 'key': ['video'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Animation makes people stop.', 'key': ['stop.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Your story in twenty seconds.', 'key': ['twenty'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [20, 's']}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K11']=dict(title='K11',scenes=[{'line': 'Posting daily is exhausting.', 'key': ['exhausting.'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Plan the week once.', 'key': ['once.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [7, ' days']}, {'line': 'We make it. Animated. Automated.', 'key': ['Automated.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K12']=dict(title='K12',scenes=[{'line': 'Every documentary needs three things.', 'key': ['three'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': False}, {'line': 'A hook. A story. And proof.', 'key': ['proof.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [3, ' parts']}, {'line': 'We make short documentaries.', 'key': ['documentaries.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K13']=dict(title='K13',scenes=[{'line': 'Most people watch on mute.', 'key': ['mute.'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Add captions. Add motion.', 'key': ['motion.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Videos that work without sound.', 'key': ['sound.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [0, ' sound']}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K14']=dict(title='K14',scenes=[{'line': 'Skip the storyboard, pay twice.', 'key': ['twice.'], 'vis': 'wall', 'pre': 0.05, 'post': 0.12, 'cont': False, 'notm': True}, {'line': 'Plan every scene first.', 'key': ['first.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [5, ' scenes']}, {'line': 'Then animation goes fast.', 'key': ['fast.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

R['K15']=dict(title='K15',scenes=[{'line': 'Your story is your best content.', 'key': ['content.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': False}, {'line': 'Research. Script. Edit.', 'key': ['Edit.'], 'vis': 'grid', 'pre': 0.05, 'post': 0.12, 'cont': True, 'cnt': [3, ' steps']}, {'line': 'We handle every step.', 'key': ['step.'], 'vis': 'motion', 'pre': 0.05, 'post': 0.12, 'cont': True}, {'line': 'Contact us to learn more.', 'layout': 'end', 'pre': 0.3, 'post': 1.2, 'cont': True, 'vis': 'end'}])

# ---- glass icons (G) and software walkthrough (W) samples ----
def _g(line,mode,icons,key=(),**k): return dict(line=line,vis='glass',mode=mode,icons=icons,key=list(key),pre=.05,post=k.pop('post',.2),**k)
def _a(line,ui,key=(),**k): return dict(line=line,vis='app',ui=ui,key=list(key),pre=.05,post=k.pop('post',.2),**k)
END=dict(line='Contact us to learn more.',layout='end',vis='end',pre=.3,post=1.2)
R['G1']=dict(title='One studio six services',scenes=[
 _g('One studio. Six ways to tell your story.','orbit',['play','reel','bulb','layers','bolt','heart'],['story.'],sfx=[('pop',.3),('pop',.5),('pop',.7),('pop',.9)]),
 _g('Animation. Documentaries. Explainers.','focus',['play','reel','bulb'],[],post=.3,sfx=[('pop',.4),('pop',1.1),('pop',1.8)],cont=True),
 _g('Logos. Motion ads. Social content.','focus',['layers','bolt','heart'],[],post=.3,sfx=[('pop',.4),('pop',1.0),('pop',1.7)]),
 END])
R['G2']=dict(title='Five tools one studio',scenes=[
 _g('Five tools. Three freelancers. One mess.','chaos',['tool','mic','doc','play','chart'],['mess.'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Or one studio that does it all.','merge',['tool','mic','doc','play','chart'],['one'],post=.3,cont=True,sfx=[('shimmer',.8)]),
 _g('Script. Voice. Animation.','focus',['doc','mic','play'],[],post=.3,sfx=[('pop',.4),('pop',1.0),('pop',1.6)]),
 END])
R['G3']=dict(title='Four steps',scenes=[
 _g('Four steps. Zero stress.','line',['bulb','doc','play','check'],['Zero'],labels=['Idea','Script','Animation','Delivery'],post=.7,sfx=[('pop',.3),('pop',.7),('pop',1.1),('pop',1.5)]),
 _g('Idea. Script. Animation. Delivery.','orbit',['bulb','doc','play','check'],[],labels=['Idea','Script','Animation','Delivery'],post=.3,cont=True),
 _g('We handle every one.','line',['bulb','doc','play','check'],['every'],labels=['Idea','Script','Animation','Delivery'],post=.6,sfx=[('pop',.3),('pop',.6),('pop',.9),('pop',1.2)]),
 END])
R['W1']=dict(title='Brief to video',scenes=[
 _a('Send us a short brief.','brief',['brief.'],title='New project',type='Product launch, 30 seconds',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('We script, animate and voice it.','timeline',['animate'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('You get the finished video.','delivered',['finished'],title='Delivery',post=.5,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['W2']=dict(title='Plan a month',scenes=[
 _a('Plan a month in one sitting.','calendar',['month'],title='Content plan',post=.9,sfx=[('tick',.3),('tick',.6),('tick',.9),('tick',1.2),('tick',1.5)]),
 _a('Everything ready before you need it.','delivered',['ready'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['W3']=dict(title='Fast feedback',scenes=[
 _a('Feedback should take seconds, not days.','feedback',['seconds,'],title='Review',post=.6,sfx=[('thud',.9),('tick',1.4),('tick',1.6),('shimmer',2.3)]),
 _a('We update it fast.','delivered',['fast.'],title='Delivery',post=.9,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

HOT=[dict(i=1,j=3,h=250,l='Watch time'),dict(i=2,j=2,h=190,l='Shares'),dict(i=3,j=1,h=300,l='Saves')]
def _c(line,key=(),**k): return dict(line=line,vis='city',hot=HOT,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['D1']=dict(title='Three numbers',scenes=[
 _c('Three numbers show if a video works.',['works.'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c('Watch time. Shares. Saves.',[],focus=True,post=.5,cont=True,sfx=[('pop',.4),('pop',1.1),('pop',1.8)]),
 _c('Check them every week.',['week.'],post=.4,sfx=[('shimmer',.6)]),
 END])

# ---- batch Mon 23 to Wed 25 Nov 2026 (R16 to R21) ----
R['G4']=dict(title='YouTube automation',scenes=[
 _g('Imagine a YouTube channel that runs itself.','orbit',['bulb','doc','mic','play','check'],['itself.'],labels=['Idea','Script','Voice','Video','Upload'],post=.3,sfx=[('pop',.3),('pop',.6),('pop',.9),('pop',1.2)]),
 _g('Idea. Script. Voice. Video. Upload.','line',['bulb','doc','mic','play','check'],[],labels=['Idea','Script','Voice','Video','Upload'],post=.4,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('pop',1.5),('pop',1.9)]),
 _g('That is YouTube Automation.','focus',['play'],['Automation.'],post=.3,cont=True,sfx=[('shimmer',.5)]),
 END])
R['K17']=dict(title='Robotic voiceover',scenes=[
 {'line':'Does your voiceover sound robotic?','key':['robotic?'],'vis':'wall','pre':.05,'post':.12,'cont':False,'notm':True},
 {'line':'Write for the ear, not the eye.','key':['ear,'],'vis':'motion','pre':.05,'post':.12,'cont':True},
 {'line':'Short lines. Natural pauses.','key':['pauses.'],'vis':'grid','pre':.05,'post':.12,'cont':True},
 {'line':'We script and voice every video.','key':['voice'],'vis':'motion','pre':.05,'post':.12,'cont':True},
 {'line':'Contact us to learn more.','layout':'end','pre':.3,'post':1.2,'cont':True,'vis':'end'}])
R['W4']=dict(title='Clear feedback',scenes=[
 _a('Clear feedback means fewer revisions.','feedback',['fewer'],title='Review',post=.6,sfx=[('thud',.9),('tick',1.4),('tick',1.6),('shimmer',2.3)]),
 _a('We script, animate and voice it.','timeline',['animate'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('Your video is ready sooner.','delivered',['sooner.'],title='Delivery',post=.9,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['K19']=dict(title='Documentary questions',scenes=[
 {'line':'Great documentaries start with questions.','key':['questions.'],'vis':'motion','pre':.05,'post':.12,'cont':False},
 {'line':'Ask open ones. Then stay quiet.','key':['quiet.'],'vis':'grid','pre':.05,'post':.12,'cont':True},
 {'line':'We make short documentaries.','key':['documentaries.'],'vis':'motion','pre':.05,'post':.12,'cont':True},
 {'line':'Contact us to learn more.','layout':'end','pre':.3,'post':1.2,'cont':True,'vis':'end'}])
HOT2=[dict(i=1,j=3,h=210,l='Hook A'),dict(i=2,j=2,h=300,l='Hook B'),dict(i=3,j=1,h=250,l='Hook C')]
def _c2(line,key=(),**k): return dict(line=line,vis='city',hot=HOT2,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['D2']=dict(title='Test your hooks',scenes=[
 _c2('Which hook works best? Test it.',['Test'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c2('Change one thing. Compare.',['one'],focus=True,post=.4,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c2('Keep the winner.',['winner.'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['G5']=dict(title='One story three formats',scenes=[
 _g('One story. Three formats.','orbit',['reel','play','heart'],['Three'],labels=['Documentary','Explainer','Social reel'],post=.3,sfx=[('pop',.3),('pop',.6),('pop',.9)]),
 _g('We repurpose it for you.','line',['reel','play','heart'],['repurpose'],labels=['Documentary','Explainer','Social reel'],post=.4,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1)]),
 _g('Animation. Documentaries. Social content.','focus',['play','reel','heart'],[],post=.3,cont=True,sfx=[('pop',.4),('pop',1.1),('pop',1.8)]),
 END])

R['G6']=dict(title='Robotic voiceover',scenes=[
 _g('Does your voiceover sound robotic?','chaos',['mic','doc','clock','tool'],['robotic?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Write for the ear, not the eye.','focus',['doc','mic'],['ear,'],labels=['Script','Voice'],post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _g('Short lines. Natural pauses.','line',['doc','clock','mic'],['pauses.'],labels=['Short lines','Pauses','Voice'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 _g('We script and voice every video.','focus',['doc','mic','play'],['voice'],post=.3,cont=True,sfx=[('pop',.4),('pop',1.0),('pop',1.6)]),
 END])
R['W5']=dict(title='Documentary questions',scenes=[
 _a('Great documentaries start with questions.','brief',['questions.'],title='Documentary',type='How did it all start?',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Research. Script. Edit.','timeline',['Edit.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We make short documentaries.','delivered',['documentaries.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

# ---- batch R22 to R26 (scheduled Sat 21 18:30 to Mon 23 18:30) ----
R['G7']=dict(title='Sound design',scenes=[
 _g('Great animation is half sound.','orbit',['mic','bolt','heart','play'],['sound.'],labels=['Voice','Effects','Music','Video'],post=.3,sfx=[('pop',.3),('pop',.6),('pop',.9),('pop',1.2)]),
 _g('Voice. Effects. Soft music.','line',['mic','bolt','heart'],[],labels=['Voice','Effects','Music'],post=.4,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 _g('We mix all of it for you.','focus',['mic','bolt','heart'],['mix'],post=.3,cont=True,sfx=[('pop',.4),('pop',1.0),('pop',1.6)]),
 END])
R['W6']=dict(title='Brand consistency',scenes=[
 _a('Your videos should look like one brand.','brief',['one'],title='Brand style',type='Same colors, same motion',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('We keep every video on style.','timeline',['style.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('Consistent. Recognizable. Ready.','delivered',['Recognizable.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['G8']=dict(title='Short video length',scenes=[
 _g('How long should a reel be?','chaos',['clock','play','chart','reel'],['long'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Under fifteen seconds.','focus',['clock'],['fifteen'],labels=['15 sec'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We cut every reel to fit.','line',['doc','clock','reel'],['fit.'],labels=['Script','Timing','Reel'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['W7']=dict(title='Product launch video',scenes=[
 _a('Launching a product? Show it moving.','brief',['moving.'],title='Product launch',type='Explainer video, 30 seconds',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('We script, animate and voice it.','timeline',['animate'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('Launch day, your video is ready.','delivered',['ready.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['G9']=dict(title='Documentary vs explainer',scenes=[
 _g('Documentary or explainer video?','chaos',['reel','play','bulb','doc'],['or'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Stories need a documentary.','focus',['reel','heart'],['documentary.'],labels=['Documentary','Story'],post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _g('Products need an explainer.','focus',['play','bulb'],['explainer.'],labels=['Explainer','Product'],post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 END])

# ---- batch R33 to R36 (19 Nov 2026) for Tue 24 and Wed 25 Nov ----
R['R33']=dict(title='Explainer script',scenes=[
 _a('How do you write an explainer script?','brief',['script?'],title='Explainer script',type='Problem, solution, action',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Problem first. One idea per line.','timeline',['first.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We write it, you approve it.','delivered',['approve'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R34']=dict(title='First frame',scenes=[
 _g('Your first frame is your thumbnail.','chaos',['play','reel','bulb','chart'],['thumbnail.'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Show the hook right away.','focus',['bulb'],['hook'],labels=['Hook'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We design every first frame.','line',['bulb','reel','play'],['first'],labels=['Hook','Visual','Reel'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
HOT3=[dict(i=1,j=3,h=300,l='Start'),dict(i=2,j=2,h=220,l='Middle'),dict(i=3,j=1,h=140,l='End')]
def _c3(line,key=(),**k): return dict(line=line,vis='city',hot=HOT3,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R35']=dict(title='Viewer drop-off',scenes=[
 _c3('Where do viewers drop off?',['drop'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c3('Cut the slow middle.',['middle.'],focus=True,post=.4,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c3('Every second must earn its place.',['earn'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R36']=dict(title='Video format',scenes=[
 _a('Which video format should you use?','brief',['format'],title='Video format',type='Vertical 9:16 reel',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Vertical for reels. Wide for YouTube.','timeline',['Vertical'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We deliver every size you need.','delivered',['every'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

# ---- batch R37 to R40 (23 Nov 2026) for Thu 26 and Fri 27 Nov ----
R['R37']=dict(title='Logo animation',scenes=[
 _g('Why animate your logo?','chaos',['play','layers','bolt','heart'],['logo?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('It makes every video feel branded.','focus',['layers'],['branded.'],labels=['Logo'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate it for every format.','line',['layers','play','reel'],['every'],labels=['Logo','Intro','Reel'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R38']=dict(title='Motion ads',scenes=[
 _a('Short motion ads beat static ads.','brief',['motion'],title='Motion ad',type='Social ad, 15 seconds',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('One message. One clear call to action.','timeline',['message.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We deliver ads ready to run.','delivered',['ready'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R39']=dict(title='Captions on mute',scenes=[
 _g('Most people watch with the sound off.','chaos',['play','mic','doc','reel'],['off.'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Add captions to every video.','focus',['doc'],['captions'],labels=['Captions'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We add them for you.','line',['mic','doc','play'],['you.'],labels=['Voice','Captions','Reel'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R40']=dict(title='Documentary research',scenes=[
 _a('Great documentaries start with research.','brief',['research.'],title='Documentary',type='Research, script, edit',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('We research, script and edit it.','timeline',['research,'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('You get a story worth sharing.','delivered',['story'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

# ---- batch R41 to R45 (25 Nov 2026) for Sat 28 Nov to Mon 30 Nov ----
R['R41']=dict(title='Content calendar',scenes=[
 _g('Why plan a content calendar?','chaos',['doc','play','reel','bulb'],['calendar?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Plan once. Post all month.','focus',['doc'],['month.'],labels=['Calendar'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We build the whole month.','line',['doc','reel','play'],['whole'],labels=['Plan','Reel','Post'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
HOT4=[dict(i=1,j=3,h=140,l='Week 1'),dict(i=2,j=2,h=220,l='Week 2'),dict(i=3,j=1,h=300,l='Week 3')]
def _c4(line,key=(),**k): return dict(line=line,vis='city',hot=HOT4,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R42']=dict(title='Posting consistency',scenes=[
 _c4('How often should you post?',['often'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c4('Steady beats rare bursts.',['Steady'],focus=True,post=.4,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c4('We keep your feed active.',['active.'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R43']=dict(title='Animation vs live action',scenes=[
 _a('Why choose animation over live action?','brief',['animation'],title='Animated explainer',type='No cameras needed',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('No cameras. No reshoots.','timeline',['reshoots.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We animate your idea.','delivered',['idea.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R44']=dict(title='Call to action',scenes=[
 _g('What should your call to action say?','chaos',['bolt','mic','check','play'],['say?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('One clear next step.','focus',['check'],['step.'],labels=['Action'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We end every video with one.','line',['play','bolt','check'],['one.'],labels=['Video','Hook','Action'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R45']=dict(title='Video brief',scenes=[
 _a('What belongs in a video brief?','brief',['brief?'],title='Video brief',type='Goal, audience, length',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Goal. Audience. Length.','timeline',['Audience.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We turn it into a video.','delivered',['video.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

# ---- batch R46 to R52 (28 Nov 2026) for Tue 1 Dec to Tue 8 Dec ----
R['R46']=dict(title='Product demo video',scenes=[
 _g('Why make a product demo video?','chaos',['tool','play','check','doc'],['demo'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Show it working in seconds.','focus',['play'],['seconds.'],labels=['Demo'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate your product story.','line',['tool','play','check'],['story.'],labels=['Product','Demo','Result'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R47']=dict(title='Content packages',scenes=[
 _a('Need a month of social content?','calendar',['month'],title='Content package',post=.9,sfx=[('tick',.3),('tick',.6),('tick',.9),('tick',1.2),('tick',1.5)]),
 _a('We make the whole package.','delivered',['package.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
HOT5=[dict(i=1,j=3,h=210,l='Reel 1'),dict(i=2,j=2,h=300,l='Reel 2'),dict(i=3,j=1,h=250,l='Reel 3')]
def _c5(line,key=(),**k): return dict(line=line,vis='city',hot=HOT5,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R48']=dict(title='Which videos work',scenes=[
 _c5('Which of your videos work best?',['best?'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c5('Compare them. Keep the winners.',['winners.'],focus=True,post=.4,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c5('We make more of what works.',['works.'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R49']=dict(title='Testimonial video',scenes=[
 _g('Why use customer testimonial videos?','chaos',['heart','play','check','mic'],['testimonial'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Real stories build trust.','focus',['heart'],['trust.'],labels=['Trust'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We edit them into short reels.','line',['mic','play','heart'],['short'],labels=['Voice','Reel','Trust'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R50']=dict(title='Production timeline',scenes=[
 _a('How long does an animated video take?','brief',['long'],title='Animated video',type='Brief to delivery',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Script, voice, animation, delivery.','timeline',['delivery.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We keep you updated.','delivered',['updated.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R51']=dict(title='Intro and outro',scenes=[
 _g('Does your video need an intro?','chaos',['play','layers','bolt','heart'],['intro?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Keep it short. Keep it branded.','focus',['layers'],['branded.'],labels=['Intro'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate intros and outros.','line',['layers','play','bolt'],['outros.'],labels=['Intro','Video','Outro'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
HOT6=[dict(i=1,j=3,h=180,l='Week 1'),dict(i=2,j=2,h=250,l='Week 2'),dict(i=3,j=1,h=320,l='Week 3')]
def _c6(line,key=(),**k): return dict(line=line,vis='city',hot=HOT6,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R52']=dict(title='Monthly review',scenes=[
 _c6('Do you review your videos monthly?',['monthly?'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c6('Small tweaks add up over time.',['tweaks'],focus=True,post=.4,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c6('We refine your content every month.',['month.'],post=.4,sfx=[('shimmer',.6)]),
 END])

# ---- batch R53 to R58 (3 Dec 2026) for Wed 9 Dec to Tue 15 Dec ----
R['R53']=dict(title='Onboarding video',scenes=[
 _g('Do new customers get lost after signing up?','chaos',['doc','tool','bulb','check'],['lost'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Show them the first steps.','focus',['play'],['first'],labels=['Onboarding'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate onboarding videos.','line',['doc','play','check'],['onboarding'],labels=['Sign up','Learn','Use'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R54']=dict(title='FAQ video',scenes=[
 _a('Tired of answering the same questions?','brief',['same'],title='FAQ video',type='Top questions answered',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Turn them into short videos.','timeline',['short'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We animate your answers.','delivered',['answers.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R55']=dict(title='Seasonal campaign',scenes=[
 _g('Is your holiday campaign ready?','chaos',['bolt','heart','reel','clock'],['holiday'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Plan seasonal videos early.','focus',['clock'],['early.'],labels=['Season'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We make festive motion ads.','line',['bolt','reel','heart'],['festive'],labels=['Idea','Ad','Launch'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
HOT7=[dict(i=1,j=3,h=160,l='Morning'),dict(i=2,j=2,h=300,l='Midday'),dict(i=3,j=1,h=230,l='Evening')]
def _c7(line,key=(),**k): return dict(line=line,vis='city',hot=HOT7,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R56']=dict(title='Best posting time',scenes=[
 _c7('When should you post your reels?',['When'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c7('Test three times. Keep the best.',['best.'],focus=True,post=.4,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c7('We schedule around your data.',['data.'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R57']=dict(title='Recruitment video',scenes=[
 _a('Want better job applicants?','brief',['applicants?'],title='Recruitment video',type='Team, culture, role',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Show the team behind the role.','feedback',['team'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We make recruitment videos.','delivered',['recruitment'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R58']=dict(title='Year in review',scenes=[
 _g('How will you share your year?','chaos',['chart','heart','play','mic'],['year?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('A short year in review film.','focus',['reel'],['review'],labels=['Your year'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We turn it into a mini documentary.','line',['mic','reel','heart'],['documentary.'],labels=['Story','Film','Share'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])

# ---- batch R59 to R60 (7 Dec 2026) for Wed 16 and Thu 17 Dec ----
R['R59']=dict(title='Video quote',scenes=[
 _a('Need a quote for your video?','brief',['quote'],title='Video quote',type='Length, style, deadline',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Share your goal and your date.','calendar',['date.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We reply with a clear plan.','delivered',['plan.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R60']=dict(title='Startup pitch video',scenes=[
 _g('Can you pitch in sixty seconds?','chaos',['bulb','chart','play','bolt'],['sixty'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Show the problem. Show the fix.','focus',['bulb'],['fix.'],labels=['Your idea'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate startup pitch videos.','line',['bulb','play','chart'],['pitch'],labels=['Problem','Fix','Growth'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])

# ---- batch R61 to R67 (14 Dec 2026) for Fri 18 to Fri 25 Dec ----
HOT8=[dict(i=1,j=3,h=120,l='24 fps'),dict(i=2,j=2,h=150,l='30 fps'),dict(i=3,j=1,h=300,l='60 fps')]
def _c8(line,key=(),**k): return dict(line=line,vis='city',hot=HOT8,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R61']=dict(title='Frame rate',scenes=[
 _c8('How many frames make one second?',['frames'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c8('Film uses twenty four. Reels often thirty.',['thirty.'],focus=True,post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c8('We pick the right one.',['right'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R62']=dict(title='Training video',scenes=[
 _a('Still training staff with long documents?','brief',['documents?'],title='Training video',type='One task, step by step',post=.9,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Show each step on screen.','timeline',['step'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We make short training videos.','delivered',['training'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R63']=dict(title='Homepage video',scenes=[
 _g('Does your homepage explain you fast?','chaos',['bulb','play','doc','clock'],['fast?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Put one short video up top.','focus',['play'],['video'],labels=['Homepage'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We make homepage explainer videos.','line',['doc','bulb','play'],['explainer'],labels=['Script','Idea','Video'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R64']=dict(title='Case study video',scenes=[
 _a('Got a great client result?','brief',['result?'],title='Case study video',type='Problem, fix, result',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Tell it as a short story.','feedback',['story.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We produce case study videos.','delivered',['case'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R65']=dict(title='Animated infographics',scenes=[
 _g('Is your data putting people to sleep?','chaos',['chart','doc','clock','bulb'],['sleep?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Turn numbers into moving graphics.','focus',['chart'],['moving'],labels=['Your data'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate reports and data.','line',['doc','chart','play'],['animate'],labels=['Report','Chart','Video'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
HOT9=[dict(i=1,j=3,h=75,l='15s: 37 words'),dict(i=2,j=2,h=150,l='30s: 75 words'),dict(i=3,j=1,h=300,l='60s: 150 words')]
def _c9(line,key=(),**k): return dict(line=line,vis='city',hot=HOT9,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R66']=dict(title='Script word count',scenes=[
 _c9('How many words fit your video?',['words'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c9('About seventy five in thirty seconds.',['seventy'],focus=True,post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c9('We write tight scripts for you.',['tight'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R67']=dict(title='New year video plan',scenes=[
 _a('Are next year\'s videos planned?','brief',['planned?'],title='Video plan',type='January to March',post=1.1,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Book your January dates early.','calendar',['January'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We plan and produce them.','delivered',['produce'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

# ---- batch R68 to R73 (21 Dec 2026) for Sat 26 Dec to Fri 1 Jan ----
HOT10=[dict(i=1,j=3,h=60,l='720p'),dict(i=2,j=2,h=130,l='1080p'),dict(i=3,j=1,h=300,l='4K')]
def _c10(line,key=(),**k): return dict(line=line,vis='city',hot=HOT10,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R68']=dict(title='Year end sale video',scenes=[
 _g('Running a year end sale?','chaos',['bolt','clock','heart','chart'],['sale?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Show the offer in ten seconds.','focus',['clock'],['ten'],labels=['Your offer'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate sale ads that sell.','line',['bolt','play','chart'],['sell.'],labels=['Offer','Ad','Sales'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R69']=dict(title='Multilingual video',scenes=[
 _a('Need your video in two languages?','brief',['languages?'],title='Multilingual video',type='English plus one more',post=.9,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Keep one design. Swap the voice.','timeline',['voice.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We deliver every version.','delivered',['version.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R70']=dict(title='Behind the scenes video',scenes=[
 _g('Do customers see how you work?','chaos',['reel','mic','doc','play'],['work?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Show the process on camera.','focus',['reel'],['process'],labels=['Behind the scenes'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We edit behind the scenes stories.','line',['reel','mic','play'],['stories.'],labels=['Film','Voice','Story'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R71']=dict(title='Video resolution',scenes=[
 _c10('What size is a reel?',['reel?'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c10('Ten eighty by nineteen twenty.',['nineteen'],focus=True,post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c10('We export the right size.',['right'],post=.4,sfx=[('shimmer',.6)]),
 END])
R['R72']=dict(title='Customer thank you video',scenes=[
 _a('Did you thank your customers?','brief',['thank'],title='Thank you video',type='Short, warm, 15 seconds',post=1.0,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Say it in a short animation.','timeline',['animation.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We make thank you videos.','delivered',['thank'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R73']=dict(title='Brand refresh',scenes=[
 _g('Is your logo ready for 2027?','chaos',['layers','bulb','play','bolt'],['logo'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Give it motion in a fresh intro.','focus',['layers'],['motion'],labels=['Your logo'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate logos and brands.','line',['layers','play','bolt'],['animate'],labels=['Logo','Intro','Ads'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])

# ---- batch R74 to R76 (24 Dec 2026) for Sat 2 Jan to Tue 5 Jan ----
R['R74']=dict(title='Event recap video',scenes=[
 _a('Did your event end too soon?','brief',['event'],title='Event recap video',type='Highlights in 15 seconds',post=1.0,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Share the best moments fast.','timeline',['moments'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We cut event recap videos.','delivered',['recap'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R75']=dict(title='Webinar teaser video',scenes=[
 _g('Is your webinar a secret?','chaos',['mic','clock','play','bulb'],['secret?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Tease it with a short clip.','focus',['play'],['tease'],labels=['Your webinar'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate webinar teasers.','line',['mic','play','bolt'],['teasers.'],labels=['Topic','Clip','Signups'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R76']=dict(title='Feature announcement video',scenes=[
 _a('Launching a new feature?','brief',['feature?'],title='Feature video',type='One feature, one clip',post=1.0,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Show it working in ten seconds.','calendar',['ten'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We animate feature updates.','delivered',['updates.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])

# ---- batch R77 to R79 (28 Dec 2026) for Wed 6 to Fri 8 Jan ----
HOT11=[dict(i=1,j=3,h=75,l='15 sec: hook'),dict(i=2,j=2,h=150,l='30 sec: story'),dict(i=3,j=1,h=300,l='60 sec: explainer')]
def _c11(line,key=(),**k): return dict(line=line,vis='city',hot=HOT11,key=list(key),pre=.05,post=k.pop('post',.2),**k)
R['R77']=dict(title='Product teaser clip',scenes=[
 _g('Is your product still a surprise?','chaos',['bulb','clock','play','bolt'],['surprise?'],post=.3,sfx=[('tick',.3),('tick',.8),('tick',1.4)]),
 _g('Tease it before launch day.','focus',['bulb'],['tease'],labels=['Your product'],post=.3,cont=True,sfx=[('pop',.5),('shimmer',1.0)]),
 _g('We animate product teasers.','line',['bulb','play','bolt'],['teasers.'],labels=['Idea','Clip','Buzz'],post=.5,cont=True,sfx=[('pop',.3),('pop',.8),('pop',1.3)]),
 END])
R['R78']=dict(title='Client testimonial animation',scenes=[
 _a('Do clients love your work?','brief',['love'],title='Client story video',type='Quote plus motion',post=1.0,sfx=[('tick',.4),('tick',.55),('tick',.7),('tick',.85),('thud',1.9)]),
 _a('Turn their words into a clip.','timeline',['clip.'],title='Studio',post=.5,cont=True,sfx=[('pop',.3),('pop',.7),('pop',1.1),('shimmer',1.9)]),
 _a('We animate client stories.','delivered',['stories.'],title='Delivery',post=.5,cont=True,sfx=[('pop',.5),('pop',.8),('pop',1.1),('shimmer',1.5)]),
 END])
R['R79']=dict(title='Video length options',scenes=[
 _c11('Which video length do you need?',['length'],post=.3,sfx=[('pop',.5),('pop',.8),('pop',1.1)]),
 _c11('Fifteen for hooks, sixty to explain.',['sixty'],focus=True,post=.3,cont=True,sfx=[('pop',.4),('pop',1.1)]),
 _c11('We cut every length for you.',['every'],post=.4,sfx=[('shimmer',.6)]),
 END])
