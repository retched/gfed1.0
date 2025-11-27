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

$login = $cgi->param('login');
$pass = $cgi->param('pass');

$font = $cgi->param('font');
$table = $cgi->param('table');
$bgcolor = $cgi->param('bgcolor');
$link = $cgi->param('link');
$background = $cgi->param('background');

if($login eq 'admin' and encrypt($pass) eq $roster{'admin'}[$l_pass]){
  $news = $cgi->param('news');
  $news =~ s/\t/ /g;
  $news =~ s/\r\n/\|/g;
  $news =~ s/&lt;/</g;
  $news =~ s/&gt;/>/g;
  $roster{'admin'}[$l_news] = $news;

  $msg = $cgi->param('msg');
  $msg =~ s/\t/ /g;
  $msg =~ s/\r\n/\|/g;
  $msg =~ s/&lt;/</g;
  $msg =~ s/&gt;/>/g;
  $roster{'admin'}[$l_msg] = $msg;

  saveleague($leagueid);
  printadmin();
}else{
  error("You do not have access to post news");
}
