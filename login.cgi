#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;
 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);
$roster{'admin'}[$l_hits]++;
saveleague($leagueid);

if($ARGV[1] eq 'login'){
 if($cgi->param('login')){
   $login = $cgi->param('login');
   $pass = $cgi->param('pass');
 }elsif($cgi->cookie('login')){
   $login = $cgi->cookie('login');
   $pass = $cgi->cookie('pass');
 }else{
   error("No User was specified");
   exit;
 }

 if(exists($roster{$login}) == 0){
   error("<b>$login</b> is not a valid login");
   exit;
 }

 if($login eq 'admin' and encrypt($pass) eq $roster{'admin'}[$l_pass]){

   $login = 'admin';
   
   $roster{'admin'}[$l_lastlogin] = time();
   $roster{'admin'}[$l_lastip] = $ENV{'REMOTE_HOST'};
   saveleague($leagueid);

   printadmin();
   exit;
 }

 if($roster{$login}[$c_pass] ne encrypt($pass)){
   if($login eq 'admin'){
     $roster{'admin'}[$l_bad]++;
     saveleague($leagueid);
   }
   $pstr = encrypt($pass);
   error("invalid password for $login");
   exit;
 }

 $roster{$login}[$c_logintime] = time();
 saveleague($leagueid);

 print "Set-cookie: login=$login; path=/; domain=.$domain","\n";
 print "Set-cookie: pass=$pass; path=/; domain=.$domain","\n";
 printpage($login,'');

}else{

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

$size = keys(%roster) - 1;

printheader('');

print <<EOF;
 <TABLE BGCOLOR="$table" WIDTH="80%" CELLPADDING="10">
 <TR>
   <TD VALIGN="top" ALIGN="left" width="20%">
EOF

printmenu();

$roster{'admin'}[$l_msg] =~ s/\|/<br>\r\n/g;
print <<EOF;
    </FONT>
   </TD>
   </TD>
   <TD ALIGN="center">
   <FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
   Welcome to<br>
   <b>$roster{'admin'}[$l_name]</b><br>
   owned by<br>
   <A HREF="mailto:$roster{'admin'}[$l_email]"><b>$roster{'admin'}[$l_oname]</b></A><br>
   <p>
   $roster{'admin'}[$l_msg]
   <p>
   <b>$size</b> of <b>$roster{'admin'}[$l_max]</b> spots filled on the <A HREF="$script_path/roster.cgi?$leagueid">roster</a><p>
   <FORM METHOD="POST" ACTION="$script_path/login.cgi?$leagueid+login">
    Login: <INPUT TYPE="TEXT" NAME="login" SIZE="7" MAXLENGTH="7"><BR>
    Pass: <INPUT TYPE="PASSWORD" NAME="pass" SIZE="7" MAXLENGTH="10"><BR>
    <INPUT TYPE="IMAGE" SRC="images/login.gif" WIDTH="75" HEIGTH="25" BORDER="0"><br>
   </FORM>
   <p>
EOF

if($roster{'admin'}[$l_lock] ne ''){
  print "<img src=images/lock.gif width=15 height=15><br>This league is locked. You must have the fed password to create a wrestler.<p>\n";
}else{
  print "<img src=images/unlock.gif width=15 height=15><p>\n";
}

if($size >= $roster{'admin'}[$l_max]){
  print "This league is not currently accepting applications<br>\n";
}else{
  print "<A HREF=\"$script_path/create.cgi?$leagueid\">Create a wrestler for this league</a><br>\n";
}

print <<EOF;
   </FONT>
   </TD>
 </TR>
 </TABLE>
</CENTER>
</BODY>
</HTML>
EOF
}


