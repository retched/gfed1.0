#!/usr/bin/perl

push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");

$image_path = "D:/inetpub/hosted/geeksoft.com/fed/images/";
$file_path = "D:/inetpub/hosted/geeksoft.com/fed/files/";
$script_path = "http://www.geeksoft.net/fed";
$domain = "geeksoft.net";

@types = ('Brawler','Mat Technition','Luchadore','High Flyer','Big Man','Martial Artist','Hardcore','Woman Valet','Manager','Woman Wrestler','All-Rounder');
@mtypes = ('Normal','Submission','Hardcore','Cage','Ladder','Hell in the Cell');
@finishes = ('Random','Pin','Submission','Finisher','DQ','Count Out','Double Count Out','Double DQ');

#CHARACTER CONSTANTS
$c_login = 0;
$c_name = 1;
$c_email = 2;
$c_pass = 3;
$c_feet = 4;
$c_inches = 5;
$c_weight = 6;
$c_style = 7;
$c_move = 8;
$c_mtype = 9;
$c_str = 10;
$c_spe = 11;
$c_vit = 12;
$c_cha = 13;
$c_points = 15;
$c_hasopp = 16;
$c_wins = 17;
$c_losses = 18;
$c_title = 19;
$c_challenges = 20;
$c_logintime = 21;
$c_postedrp = 22;
$c_defaultpass = 23;
$c_stable = 24;

#LEAGUE CONSTANTS
$l_name = 0;
$l_oname = 1;
$l_email = 2;
$l_max = 3;
$l_event = 4;
$l_pass = 5;
$l_bgcolor = 6;
$l_tcolor = 7;
$l_fcolor = 8;
$l_lcolor = 9;
$l_background = 10;
$l_news = 11;
$l_hits = 12;
$l_lock = 13;
$l_msg = 14;
$l_eventlock = 15;
$l_lastlogin = 16;
$l_lastip = 17;
$l_bad = 18;

#FUNCTIONS

sub printmenu{
  my($font) = $roster{'admin'}[$l_fcolor];
  my($table) = $roster{'admin'}[$l_tcolor];
  my($bgcolor) = $roster{'admin'}[$l_bgcolor];
  my($link) = $roster{'admin'}[$l_lcolor];
  my($background) = $roster{'admin'}[$l_background];
  $event = $roster{'admin'}[$l_event];
  $event =~ s/ /&nbsp;/g;

print <<EOF;
    <FONT FACE="verdana, arial, helvetica" COLOR="$font" SIZE="1">
    <CENTER><B>Links</B></CENTER><BR>
    <B>[</b><a href=$script_path/login.cgi?$leagueid>Login Screen</a><b>]</b><br>
EOF

if(($cgi->cookie('login') ne '' or $login) and ($cgi->cookie('pass') ne '' or $pass)){
 print "<B>[</b><a href=$script_path/login.cgi?$leagueid+login>User Page</a><b>]</b><br>\n";
}

print <<EOF;
    <b>[</b><a href=$script_path/rankings.cgi?$leagueid>Rankings</a><b>]</b><br>
    <b>[</b><a href=$script_path/news.cgi?$leagueid>News</a><b>]</b><br>
    <b>[</b><a href=$script_path/roster.cgi?$leagueid>Roster</a><b>]</b><br>
    <b>[</b><a href=$script_path/viewstables.cgi?$leagueid>Stables</a><b>]</b><br>
    <b>[</b><a href=$script_path/rpboard.cgi?$leagueid+view>Roleplay Board</a><b>]</b><br>
    <b>[</b><a href=$script_path/results.cgi?$leagueid>Latest Results</a><b>]</b><br>
    <b>[</b><a href=$script_path/card.cgi?$leagueid>$event</a><b>]</b><br>
EOF

if(($cgi->cookie('login') ne '' or $login) and ($cgi->cookie('pass') ne '' or $pass)){
 print "<B>[</b><a href=$script_path/logout.cgi?$leagueid>Logout</a><b>]</b><br>\n";
}
    
print <<EOF;
    </FONT>
    <p>
EOF
}

sub printheader{
  my($msg) = shift(@_);
  my($font) = $roster{'admin'}[$l_fcolor];
  my($table) = $roster{'admin'}[$l_tcolor];
  my($bgcolor) = $roster{'admin'}[$l_bgcolor];
  my($link) = $roster{'admin'}[$l_lcolor];
  my($background) = $roster{'admin'}[$l_background];

print "Content-type: text/html\n\n";
print <<EOF;
<HTML>
<TITLE>$roster{'admin'}[$l_name]</TITLE>
<BODY BACKGROUND="$image_path/$background" BGCOLOR="$bgcolor" LINK="$link" ALINK="$link" VLINK="$link">
<BASEFONT FACE="verdana, arial, helvetica" COLOR="$font" SIZE="2">
<CENTER>
 <TABLE WIDTH="80%" BGCOLOR="$table">
 <TR>
   <TD ALIGN="center">
   <FONT FACE="verdana, arial" SIZE="3" COLOR="$font">
   <B>$roster{'admin'}[$l_name]</B><br>
   </FONT>
   <FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
   $msg
   </FONT>
   </TD>
  </TR>
  </TABLE>

EOF

}

sub error{
  my($msg) = shift(@_);
  my($font) = $roster{'admin'}[$l_fcolor];
  my($table) = $roster{'admin'}[$l_tcolor];
  my($bgcolor) = $roster{'admin'}[$l_bgcolor];
  my($link) = $roster{'admin'}[$l_lcolor];
  my($background) = $roster{'admin'}[$l_background];

  printheader($msg);

EOF
}

sub openleague{
  my($lname) = shift(@_);
  my($fname) = $file_path.$lname.".pl";
  my($line,$key);
  my(@list);

  open(FILE,$fname) or error("Unable to open $fname"),exit;
  while(<FILE>){
    $line = $_;
    chomp($line);
    if(length($line) > 3){
      @list = split(/\t/,$line);
      $key = shift(@list);
      for($x=0;$x<25;$x++){
        $roster{$key}[$x] = shift(@list); 
      }
    }
  }
  close(FILE);
}

sub saveleague{
  my($lname) = shift(@_);
  my($fname) = $file_path.$lname.".pl";
  my($line,$key);
  my(@list);

  open(FILE,">$fname") or error("Unable to open $fname"),exit;
  @keys = keys(%roster);
  foreach $key (@keys){
    $line = $key;
    for($x=0;$x<25;$x++){
      $line = $line."\t$roster{$key}[$x]";
    }
    print FILE "$line\n";
  }
  close(FILE);
}

sub printadmin{

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];
$roster{'admin'}[$l_news] =~ s/\|/\r\n/g;
$roster{'admin'}[$l_msg] =~ s/\|/\r\n/g;

$roster{'admin'}[$l_news] =~ s/</&lt;/g;
$roster{'admin'}[$l_msg] =~ s/>/&gt;/g;

printheader("Administration");

print <<EOF;
 <P>
 <TABLE WIDTH="80%" BGCOLOR="$table">
 <TR>
   <TD ALIGN="left"> 
   <FONT FACE="verdana, arial" SIZE="2" COLOR="$font">

<CENTER>
  <a href=$script_path/login.cgi?$leagueid>Go to Login Screen</a>
<p>
  Set Website Appearance
</CENTER>

   <FORM METHOD="POST" ACTION="$script_path/colors.cgi?$leagueid">
   <INPUT TYPE="hidden" NAME="login" VALUE="$login">
   <INPUT TYPE="hidden" NAME="pass" VALUE="$pass">

<CENTER>
<TABLE>
<TR>
<TD>
<FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
Font Color:<br>
<SELECT NAME="font">
<OPTION VALUE="$font">Current
<OPTION VALUE="black">Black
<OPTION VALUE="white">White
<OPTION VALUE="blue">Blue
<OPTION VALUE="blueviolet">Blue Violet
<OPTION VALUE="cadetblue">Cadet Blue
<OPTION VALUE="cornsilk">Cornsilk
<OPTION VALUE="crimson">Crimson
<OPTION VALUE="red">Red
<OPTION VALUE="gray">Gray
<OPTION VALUE="darkgray">Dark Gray
<OPTION VALUE="navyblue">Navy Blue
<OPTION VALUE="skyblue">Sky Blue
<OPTION VALUE="#680878">Dark Purple
<OPTION VALUE="yellow">Bright Yellow
</SELECT>
</TD>
<TD>
<FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
Table Color: <br>
<SELECT NAME="table">
<OPTION VALUE="$table">Current
<OPTION VALUE="black">Black
<OPTION VALUE="white">White
<OPTION VALUE="blue">Blue
<OPTION VALUE="blueviolet">Blue Violet
<OPTION VALUE="cadetblue">Cadet Blue
<OPTION VALUE="cornsilk">Cornsilk
<OPTION VALUE="crimson">Crimson
<OPTION VALUE="red">Red
<OPTION VALUE="gray">Gray
<OPTION VALUE="darkgray">Dark Gray
<OPTION VALUE="navyblue">Navy Blue
<OPTION VALUE="skyblue">Sky Blue
<OPTION VALUE="#680878">Dark Purple
<OPTION VALUE="yellow">Bright Yellow
</SELECT>
</TD>
</TR>

<TR>
<TD>
<FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
Background Color:<br>
<SELECT NAME="bgcolor">
<OPTION VALUE="$bgcolor">Current
<OPTION VALUE="black">Black
<OPTION VALUE="white">White
<OPTION VALUE="blue">Blue
<OPTION VALUE="blueviolet">Blue Violet
<OPTION VALUE="cadetblue">Cadet Blue
<OPTION VALUE="cornsilk">Cornsilk
<OPTION VALUE="crimson">Crimson
<OPTION VALUE="red">Red
<OPTION VALUE="gray">Gray
<OPTION VALUE="darkgray">Dark Gray
<OPTION VALUE="navyblue">Navy Blue
<OPTION VALUE="skyblue">Sky Blue
<OPTION VALUE="#680878">Dark Purple
<OPTION VALUE="yellow">Bright Yellow
</SELECT>
</TD>
<TD>
<FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
Link Color:<br>
<SELECT NAME="link">
<OPTION VALUE="$link">Current
<OPTION VALUE="black">Black
<OPTION VALUE="white">White
<OPTION VALUE="blue">Blue
<OPTION VALUE="blueviolet">Blue Violet
<OPTION VALUE="cadetblue">Cadet Blue
<OPTION VALUE="cornsilk">Cornsilk
<OPTION VALUE="crimson">Crimson
<OPTION VALUE="red">Red
<OPTION VALUE="gray">Gray
<OPTION VALUE="darkgray">Dark Gray
<OPTION VALUE="navyblue">Navy Blue
<OPTION VALUE="skyblue">Sky Blue
<OPTION VALUE="#680878">Dark Purple
<OPTION VALUE="yellow">Bright Yellow
</SELECT>
</TD>
</TR>
<TR>
<TD>
<FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
Background Image:<br>
<SELECT NAME="background">
<OPTION VALUE="$background">Current
<OPTION VALUE="">None
</SELECT>
</TD><TD></TD>
</TR>
<TR><TD COLSPAN=2 ALIGN=CENTER>
<FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
<INPUT TYPE="submit" Value="Change Appearance">
</TD></TR>
</TABLE>
</FORM>
<p>
Sign a match<br>
(This will overwrite the wrestlers current match)<br>
<FORM METHOD="post" ACTION="$script_path/signmatch.cgi?$leagueid">
<INPUT NAME="login" TYPE="hidden" VALUE="$login">
<INPUT NAME="pass" TYPE="hidden" VALUE="$pass">
EOF
@logins = keys(%roster);
@logins = sort{$roster{$a}[$c_name] <=> $roster{$b}[$c_name]}@logins;
print "<SELECT NAME=\"w1\">\n";
foreach $tlogin (@logins){
  if($tlogin ne 'admin'){
    print "<OPTION VALUE=\"$tlogin\">$roster{$tlogin}[$c_name]\n";
  }
}
print "</SELECT>\n<br>\nVs.\n<br>\n<SELECT NAME=\"w2\">\n";
foreach $tlogin (@logins){
  if($tlogin ne 'admin'){
    print "<OPTION VALUE=\"$tlogin\">$roster{$tlogin}[$c_name]\n";
  }
}
print "</SELECT>\n";

print <<EOF;
<br>
<INPUT TYPE="submit" VALUE="Sign this match">
</FORM>
<p>
<FORM METHOD="post" ACTION="$script_path/sim.cgi?$leagueid+setup">
<INPUT NAME="login" TYPE="hidden" VALUE="$login">
<INPUT NAME="pass" TYPE="hidden" VALUE="$pass">
<INPUT TYPE="submit" VALUE="Simulate Matches for $roster{'admin'}[$l_event]">
</FORM>
<p>
Clicking this button will allow the wrestlers in this league to post a new roleplay. You should grade all of the current roleplays before clicking this button. Please reset the roleplay stats once a week. I suggest after your weekly event.<br>
<FORM METHOD="post" ACTION="$script_path/rpboard.cgi?$leagueid+reset">
<INPUT NAME="login" TYPE="hidden" VALUE="$login">
<INPUT NAME="pass" TYPE="hidden" VALUE="$pass">
<INPUT TYPE="submit" VALUE="Reset Roleplay Status">
</FORM>
<p>
     Select Wrestlers to remove from the league
   </CENTER>
   <FORM METHOD=POST ACTION="$script_path/update.cgi?$leagueid">
   <INPUT TYPE="HIDDEN" NAME="login" VALUE="admin">
   <INPUT TYPE="HIDDEN" NAME="pass" VALUE="$pass">
   <DL>
   <TABLE BORDER=0 WIDTH=100%><TR><TD WIDTH=40%><FONT COLOR=$roster{'admin'}[$l_fcolor]><B>Wrestler Name</B></FONT></TD><TD WIDTH=50%><FONT COLOR=$roster{'admin'}[$l_fcolor]><B>Wrestler Email</B></FONT></TD><TD WIDTH=15%><FONT COLOR=$roster{'admin'}[$l_fcolor]><B>Last Login</B></FONT></TD></TR></TABLE> 
EOF

@logins = sort(keys(%roster));
foreach $tlogin (@logins){
  if($tlogin ne 'admin'){
    $days = int((time() - $roster{$tlogin}[$c_logintime])/86400);
    print "<TABLE BORDER=0 WIDTH=100%><TR><TD WIDTH=40%><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE=\"1\"><INPUT NAME=\"todel\" TYPE=\"CHECKBOX\" VALUE=\"$tlogin\"><a href=\"$script_path/wedit.cgi?$leagueid+$tlogin+$pass\" target=\"wedit\" onclick=\"window.open('$script_path/wedit.cgi?$leagueid+$tlogin+$pass','wedit','toolbar=no,menubar=no,location=no,width=400,height=500');\"><b>$roster{$tlogin}[$c_name]</b></a></FONT></TD><TD WIDTH=50%><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE=\"1\"><A HREF=\"mailto:$roster{$tlogin}[$c_email]\">$roster{$tlogin}[$c_email]</A></FONT></TD><TD WIDTH=15%><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE=\"1\">$days Days</FONT></FONT></TD></TR></TABLE>\n";
  }
}
print <<EOF;
   </DL>
   <P>
   <center>
   Max Number of wrestlers (1-50): <INPUT TYPE="text" NAME="s_max" value="$roster{'admin'}[$l_max]" SIZE="2" MAXLENGTH="2"><br>
   Event Name:<br>
   <INPUT TYPE="text" NAME="event" VALUE="$roster{'admin'}[$l_event]" SIZE="30">
   <p>
   <b>If you set the locking password you must tell<br>
   everyone you want in your league what it is<br>
   before they can join</b><br>
   Locking Password: <INPUT TYPE="text" NAME="lock" VALUE="$roster{'admin'}[$l_lock]" SIZE="7" MAXLENGTH="7"><br>
EOF

  print "   <input type=checkbox name=eventlock value=lock";
  if($roster{'admin'}[$l_eventlock] == 1){
     print " CHECKED";
  }
  print "> Lock the next event<br>\n";

print <<EOF;
   <p>
   Change Admin Password:<br>
   <b>PASSWORD MUST BE 8 CHARACTERS!!</b><br>
   Old Pass:<br>
   <INPUT TYPE="PASSWORD" NAME="oldpass" size="7" maxlength="10"><br>
   New Pass:<br>
   <INPUT TYPE="PASSWORD" NAME="newpass" size="7" maxlength="10"><br>
   New Pass:<br>
   <INPUT TYPE="PASSWORD" NAME="newpass2" size="7" maxlength="10"><br>
   <p>
   Change League Name:<br>
   <INPUT TYPE="TEXT" NAME="lname" VALUE="$roster{'admin'}[$l_name]" size="30">
   <p>
   Change League Owner:<br>
   <INPUT TYPE="TEXT" NAME="oname" VALUE="$roster{'admin'}[$l_oname]" size="30">
   <p>

   <INPUT TYPE="SUBMIT" VALUE="Update League Information">
   </CENTER>
   </FORM>

   <CENTER>
   Change the News Section<br>
   You May use HTML to format your news
   <FORM METHOD="POST" ACTION="$script_path/postnews.cgi?$leagueid">
   <INPUT TYPE="HIDDEN" NAME="login" VALUE="$login">
   <INPUT TYPE="HIDDEN" NAME="pass" VALUE="$pass">
   News:<br>
   <TEXTAREA NAME="news" ROWS="10" COLS="50" WRAP="OFF">$roster{'admin'}[$l_news]</TEXTAREA>
   <br>
   Message: (appears on login screen)<br>
   <TEXTAREA NAME="msg" ROWS="5" COLS="50" WRAP="OFF">$roster{'admin'}[$l_msg]</TEXTAREA>
   <br>
   <INPUT TYPE="submit" VALUE="Change News/Message"> <INPUT TYPE="reset" VALUE="Clear News">
   </FORM>
   </FONT>
   </TD>
 </TR>
 </TABLE>
 <P>
 </BODY>
</HTML>
EOF

}

sub printpage{

my($login) = shift(@_);
my($pass) = $pass;
$message = shift(@_);

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

$totpoints = $roster{$login}[$c_points] + $roster{$login}[$c_str] + $roster{$login}[$c_spe] + $roster{$login}[$c_vit] + $roster{$login}[$c_cha];
$upoints = $roster{$login}[$c_str] + $roster{$login}[$c_spe] + $roster{$login}[$c_vit] + $roster{$login}[$c_cha];

printheader('');

print <<EOF;
 <P>
 <TABLE CELLPADDING="3" BGCOLOR="$table" BORDER="0">
 <TR>
 <TD VALIGN="top" ALIGN="left">
EOF

printmenu();

print <<EOF;
	  </font>
	 </td>
	 <td align=center valign=top>
	  <font face=verdana color="$font" size=2>
	  <b>$roster{$login}[$c_name]</b><br>
	  Weight: <b>$roster{$login}[$c_weight]</b> lbs.<br>
	  Height: <b>$roster{$login}[$c_feet]' $roster{$login}[$c_inches]"</b><br>
	  Style: <b>$types[$roster{$login}[$c_style]]</b><br>
	  Title: <b>$roster{$login}[$c_title]</b><br>
	  Wins: <b>$roster{$login}[$c_wins]</b><br>
	  Losses: <b>$roster{$login}[$c_losses]</b><br>
	  Stable: <b>$roster{$login}[$c_stable]</b><br>
 <p>
  <b>$message</b><br>
EOF

$rpnum = $roster{$login}[$c_postedrp] + 1;
if($roster{$login}[$c_postedrp] < 3){
print <<EOF;
  <form method=post action=$script_path/rpboard.cgi?$leagueid+form>
   <input type=hidden value=$login name=login>
   <input type=hidden value=$pass name=pass>
   <input type=submit value="Roleplay as $roster{$login}[$c_name] ($rpnum of 3)">
  </form>
EOF
}else{
  print "Three roleplays have been posted for this wrestler\n";
}

print <<EOF;
  <br>
 <table border=0>
 <tr>
 <td>
  <form method=post action=$script_path/points.cgi?$leagueid>
   <input type=hidden name=login value=$login>
   <input type=hidden name=pass value=$pass>
   <table border=0>
   <tr><td>

    <font face=verdana color=$font size=2>
    <center><b>Stats</b><br>
    Total: <b>$totpoints</b><br>
    Used: <b>$upoints</b><br>
    Available: <b>$roster{$login}[$c_points]</b><p>
    </center>
    </font>
    </td></tr>
    <tr>
    <td align=right>
     <font face=verdana color=$font size=2>
     Str (<b>$roster{$login}[$c_str]</b>) + 
     <input type=text name=str size=2 maxlength=2>
     </font>
    </td>
    </tr>
    <tr>
    <td align=right>
     <font face=verdana color=$font size=2>
     Spe (<b>$roster{$login}[$c_spe]</b>) + 
     <input type=text name=spe size=2 maxlength=2>
     </font>
    </td>
    </tr>
    <tr>
    <td align=right>
     <font face=verdana color=$font size=2>
     Vit (<b>$roster{$login}[$c_vit]</b>) + 
     <input type=text name=vit size=2 maxlength=2>
     </font>
    </td>
    </tr>
    <tr>
    <td align=right>
     <font face=verdana color=$font size=2>
     Cha (<b>$roster{$login}[$c_cha]</b>) + 
     <input type=text name=cha size=2 maxlength=2>
     </font>
    </td>
    </tr>
    <tr>
    <td align=right>
     <font face=verdana color=$font size=2>
     <input type="submit" value="Apply">
     </font>
    </td>
    </tr>
   </table>
  </form>

 </td>
 <td>&nbsp;&nbsp;&nbsp;&nbsp;</td>
 <td valign=center align=center>
  <font face=verdana color=$font size=2>
EOF
if($roster{'admin'}[$l_eventlock] == 1){
	  print "The next event<br><b>$roster{'admin'}[$l_event]</b><br> is locked<br>\n";
}else{
if($roster{$login}[$c_hasopp] == 1){
  ($opplogin,$type,$title) = split(/\+/,$roster{$login}[$c_challenges]);
  print "$mtypes[$type] Match<br>\n";
  if($title == 1){
    print "$roster{$login}[$c_title]<br>\n$roster{$opplogin}[$c_title]<br>\n";
  }
  print "<B>$roster{$login}[$c_name]</B><BR>\nVs.<BR>\n<B>$roster{$opplogin}[$c_name]</B><BR>\nhas been signed for<BR>\n<B>$roster{'admin'}[$l_event]</B><br>\n";
}else{
  if($roster{$login}[$c_challenges] eq ''){
    print "You've recieved no challenges<br>\n";
  }else{
    @chall = split(/\|/,$roster{$login}[$c_challenges]);
    print "<FORM METHOD=\"POST\" ACTION=\"$script_path/accept.cgi?$leagueid\">\n";
    print "<INPUT TYPE=\"HIDDEN\" NAME=\"login\" VALUE=\"$login\">";
    print "<INPUT TYPE=\"HIDDEN\" NAME=\"pass\" VALUE=\"$pass\">";
    print "<SELECT NAME=\"opplogin\">\n";
    foreach $challenge (@chall){
      ($opplogin,$type,$title) = split(/\+/,$challenge);
      if(exists($roster{$opplogin})){
        print "<OPTION VALUE=\"$opplogin\">$roster{$opplogin}[$c_name] ($mtypes[$type]";
        if($title == 1){
          print " $roster{$opplogin}[$c_title]";
        }
        print ")\n";
      }
    }
    print "</SELECT><BR>\n";
    print "<INPUT TYPE=\"IMAGE\" SRC=\"images/accept.gif\" WIDTH=\"75\" HEIGHT=\"25\" BORDER=\"0\">\n";
    print "</FORM>\n";
  }
  print "<FORM METHOD=\"POST\" ACTION=\"$script_path/challenge.cgi?$leagueid\">\n";
  print "<INPUT TYPE=\"HIDDEN\" NAME=\"login\" VALUE=\"$login\">";
  print "<INPUT TYPE=\"HIDDEN\" NAME=\"pass\" VALUE=\"$pass\">";
  print "<b>Make a Challenge</b><br>\n";
  print "<SELECT NAME=\"opplogin\">\n";
  @logins = keys(%roster);
  foreach $tlogin (@logins){
    if($tlogin ne 'admin' and $tlogin ne $login and $roster{$tlogin}[$c_hasopp] == 0){
      print "<OPTION VALUE=\"$tlogin\">$roster{$tlogin}[$c_name]\n";
    }
  }
  print "</SELECT><BR>\n";
  print "Gimmick:<br>\n";
  print "<SELECT NAME=\"gimmick\">\n";
  print "<OPTION VALUE=\"0\">Normal\n";
  print "</SELECT><BR>\n";
  if($roster{$login}[$c_title] ne ''){
    print "<INPUT TYPE=\"CHECKBOX\" NAME=\"title\" VALUE=\"1\">$roster{$login}[$c_title] Match\n";
  }
  print "<BR><INPUT TYPE=\"SUBMIT\" VALUE=\"Challenge\">\n";
  print "</FORM>\n";
}
}
print <<EOF;
  </font>
 </td></tr>
</table>

<FORM METHOD="POST" ACTION="$script_path/stable.cgi?$leagueid">
<INPUT TYPE="HIDDEN" NAME="login" VALUE="$login">
<INPUT TYPE="HIDDEN" NAME="pass" VALUE="$pass">
Stable: <INPUT TYPE=TEXT SIZE=20 NAME="stable"><BR>
<INPUT TYPE=SUBMIT VALUE="Change Stable">
</FORM>

<p>
<table><tr><td>
<form name=cpass method=post action=$script_path/password.cgi?$leagueid>
<input type=hidden name=login value=$login>
<table>
<tr><td colspan=2 align=left>
<font face=verdana color=$link size=1>
<b>Change Password:</b>
</font>
</td></tr>
<tr><td align=right>
<font face=verdana color=$font size=1>Old Password:</font></td>
<td align=left><font face=verdana color=$font size=1>
<input name=pass1 type=password size=7 maxlength=10>
</font></td><tr>
<tr><td align=right>
<font face=verdana color=$font size=1>
New Password:</font></td>
<td align=left>
<font face=verdana color=$font size=1>
<input name=pass2 type=password size=7 maxlength=10>
</font></td><tr>
<tr><td></td><td>
<font face=verdana color=$font size=1>
<input type=submit value=Change>
</font>
</td></tr>
</table>
</form>

</td><td>

<form name=delete method=post action=$script_path/delete.cgi?$leagueid>
<input type=hidden name=login value=$login>
<table>
<tr><td colspan=2 align=left>
<font face=verdana color=$link size=1>
<b>Delete Wrestler:</b>
</font>
</td></tr>
<tr><td align=right>
<font face=verdana color=$font size=1>Password:</font></td>
<td align=left><font face=verdana color=$font size=1>
<input name=pass type=password size=7 maxlength=10>
</font></td><tr>
<tr><td></td><td>
<font face=verdana color=$font size=1>
<input type=submit value=Delete>
</font>
</td></tr>
</table>
</form>

</td></tr></table>



</td></tr>
</table>

<p>
<a href="http://www.geeksoft.net/">Geeksoft.net</a></font>
</center>
</body>
</html>

EOF
}


sub encrypt{
  my($pass) = shift(@_);
  my($pnum);

  $pnum=0;
  for($x=0;$x<length($pass);$x++){
    $pnum = ord(substr($pass,$x,1))*(10**$x)+$pnum;
  }
  $pnum=$pnum%147142;
  my($pstr) = "$pnum";
  return $pstr;
}



1;
