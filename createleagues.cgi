#!/usr/bin/perl

push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

open(INFILE,$file_path."lid.txt");
@lids = <INFILE>;
close(INFILE);

$nleagues = @lids;
$maxleagues = 100;

close(INFILE);

use CGI;
$cgi = new CGI;

$pass = $cgi->param('lpass');

print "Content-type: text/html\n\n";

print <<EOF;

<table border=0 cellpadding=0 cellspacing=0 width=615>
<tr>
  <td width=5>&nbsp;</td>
  <td align=left valign=top width=115>
  <font STYLE="font-size:11px;" face=arial color=black>
<!--LEFT BAR-->

<b>G-Fed 1.0</b><br>
<a href=$script_path/index.shtml>Main</a><br>
<a href=$script_path/viewleagues.cgi>View Leagues</a><br>
<a href=$script_path/createleagues.cgi>Create League</a><br>

<!--END LEFT BAR-->
  </font>
  </td>
  <td width=10></td>
  <td valign=top align=left width=350>
  <font STYLE="font-size:12px;" face=arial>
<!--CONTENT-->
EOF

if($ARGV[0] eq 'create' and $nleagues < $maxleagues){

  $error = 0;

  if(length($cgi->param('lpass')) < 8){
      $error = 2;
  }

  if($error==2){
    print "Your password must be at least 8 characters";
    print_form();
  }else{

    $roster{'admin'}[$l_pass] = encrypt($pass);
    $roster{'admin'}[$l_name] = $cgi->param('lname');
    $roster{'admin'}[$l_oname] = $cgi->param('lowner');
    $roster{'admin'}[$l_max] = 25;
    $roster{'admin'}[$l_event] = $cgi->param('levent');
    $roster{'admin'}[$l_email] = $cgi->param('lemail');
    $roster{'admin'}[$l_fcolor] = "white";
    $roster{'admin'}[$l_bgcolor] = "gray";
    $roster{'admin'}[$l_tcolor] = "black";
    $roster{'admin'}[$l_lcolor] = "white";
    $roster{'admin'}[$l_lock] = encrypt($pass);
    $roster{'admin'}[$l_background] = "";
    $roster{'admin'}[$l_lastlogin] = time();

    open(IDFILE,$file_path."nlid.txt");
    $leagueid = <IDFILE>;
    chomp($leagueid);
    close(IDFILE);

    open(IDFILE,">".$file_path."nlid.txt");
    print IDFILE $leagueid+1;
    close(IDFILE);

    saveleague($leagueid);
    open(FILE,">>".$file_path."$leagueid.rp");
    close(FILE);
    open(FILE,">>".$file_path."$leagueid.card");
    close(FILE);

    open(FILE,">>".$file_path."lid.txt");
    print FILE "$leagueid\n";
    close(FILE);

    print qq(

    $roster{'admin'}[$l_oname],
    <p align=justify>
    Login to your G-Fed at:<br>
    <a href=$script_path/login.cgi?$leagueid>$script_path/login.cgi?$leagueid</a>
    <p>
    login: admin<br>
    pass: $pass
    <p align=justify>
    When you first login as admin you need to unlock your
    league. Login as admin scroll to the bottom of the screen
    you should see a box that has your password in it. Delete
    The password. If you want the league to be locked change 
    the lock password to something other than your admin pass.
    A locked league cannot be joined unless the person joining
    knows the fed pass. 

    );

  }

}else{
   printform();
}

print <<EOF;
<!--END CONTENT-->
  </font>
  </td>
  <td align=center valign=top width=135>
<!--RIGHT BAR-->
<!--#include virtual="news/rbar.html"-->
<!--END RIGHT BAR-->
  </td>
</tr> 
</table>
EOF



sub printform{

if($nleagues < $maxleagues){

print <<EOF;
<table border=0 width=100% cellpadding=15>
<tr>
<td>
<font face="verdana, arial" color=black size=2>
<h3 align=center>Welcome to G-Fed 1.0!</h3>
<p>
Currently $nleagues open
<P>
  <FORM METHOD="POST" ACTION="$script_path/createleagues.cgi?create">
  <TABLE>
  <TR>
  <TD><font color=black size=1>League Name:</TD><TD><INPUT NAME="lname" TYPE="text" SIZE="40"></TD>
  </TR>
  <TR>
  <TD><font color=black size=1>Email Address:</TD><TD><INPUT NAME="lemail" TYPE="text" SIZE="40"></TD>
  </TR>
  <TR>
  <TD><font color=black size=1>Owner Name:</TD><TD><INPUT NAME="lowner" TYPE="text" SIZE="40"></TD>
  </TR>
  <TR>
  <TD><font color=black size=1>Event Name:</TD><TD><INPUT NAME="levent" TYPE="text" SIZE="40"></TD>
  </TR>
  <TR>
  <TD><font color=black size=1>Password<br>(8 Character Minimum):</TD><TD><INPUT NAME="lpass" TYPE="password" SIZE="7" MAXLENGTH="10"></TD>
  </TR>
  <TR>
  <TD COLSPAN="2"><INPUT TYPE="submit" VALUE="Create League"></TD>
  </TR>
  </TABLE>
  </FORM>

</font>
</td>
</tr>
</table>
EOF
}else{
  print "&nbsp;<p><center>The G-Fed system is currently at<br> <h3>max capacity!</h3><br>\n";
  print "Check back soon to see if leagues are available.<br>\n</center>\n";
}

}

