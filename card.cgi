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

@keys = sort(keys(%roster));
my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

printheader('');
print <<EOF;
 <TABLE BGCOLOR="$table" WIDTH="80%">
 <TR>
   <TD VALIGN="top" ALIGN="left">
EOF

printmenu();

print <<EOF;
    </FONT>
   </TD>
   <TD WIDTH="80%" VALIGN="top"><CENTER>
   <FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
   Current Card for<BR>
   <FONT FACE="verdana, arial" SIZE="3" COLOR="$font"><B>$roster{'admin'}[$l_event]</B></FONT><P>
EOF

@logins = sort(keys(%roster));

foreach $login (@logins){
 if($roster{$login}[$c_hasopp] == 1){
  ($opplogin,$type,$title) = split(/\+/,$roster{$login}[$c_challenges]);
  print "$mtypes[$type] Match<br>\n";
  if($title == 1){
    print "$roster{$login}[$c_title]<br>\n$roster{$opplogin}[$c_title]<br>\n";
  }
  print "<B>$roster{$login}[$c_name]</B><BR>\nVs.<BR>\n<B>$roster{$opplogin}[$c_name]</B><BR>\n<P>\n";
  $roster{$opplogin}[$c_hasopp] = 0;
  $roster{$login}[$c_hasopp] = 0;
 }
}

print <<EOF;
   </FONT>
   </CENTER>
  </TD>
 </TR>
 </TABLE>
</BODY>
</HTML>
EOF
